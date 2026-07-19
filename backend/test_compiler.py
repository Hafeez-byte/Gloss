import unittest
from unittest.mock import MagicMock, patch
from pathlib import Path
import fitz

from app.core.database import Base, engine, SessionLocal
from app.models.book import Book
from app.models.paragraph import Paragraph
from app.models.compilation_progress import CompilationProgress
from app.models.annotation import WordMeaning, BackgroundKnowledge, Walkthrough
from app.services.paragraph_extractor import extract_paragraphs
from app.services.compiler import compile_book_background


class TestCompilerPipeline(unittest.TestCase):

    def setUp(self):
        # Create tables in test sqlite database (or local memory/temp database)
        # Note: app uses resolved database path from config. To make testing clean,
        # we will use the existing database but create a test book and clean it up.
        self.session = SessionLocal()
        
        # 1. Create a dummy PDF file
        self.pdf_path = Path("test_verify.pdf")
        doc = fitz.open()
        
        page1 = doc.new_page()
        page1.insert_text((100, 100), "CHAPTER I\n\nThe philosophers of antiquity sought wisdom. They defined the good life.")
        
        page2 = doc.new_page()
        page2.insert_text((100, 100), "Modern philosophy, however, took a different turn. It focused on epistemology.")
        
        doc.save(str(self.pdf_path))
        doc.close()

    def tearDown(self):
        self.session.close()
        if self.pdf_path.exists():
            self.pdf_path.unlink()

    def test_paragraph_extraction(self):
        """Test that PDF pages are split into correct cleaned paragraphs and chapters."""
        paragraphs = extract_paragraphs(self.pdf_path)
        
        # Should have 2 paragraphs (excluding chapter heading)
        self.assertEqual(len(paragraphs), 2)
        
        # Check first paragraph content and chapter assignment
        self.assertIn("philosophers of antiquity", paragraphs[0].text)
        self.assertEqual(paragraphs[0].chapter, "CHAPTER I")
        self.assertEqual(paragraphs[0].page_number, 1)
        
        # Check second paragraph
        self.assertIn("Modern philosophy", paragraphs[1].text)
        self.assertEqual(paragraphs[1].chapter, "CHAPTER I")
        self.assertEqual(paragraphs[1].page_number, 2)

    @patch("app.services.compiler.get_gemini_client")
    def test_compilation_pipeline(self, mock_get_client):
        """Test the full compilation background worker with mocked Gemini API."""
        # 1. Mock Gemini Client responses
        mock_client = MagicMock()
        mock_get_client.return_value = mock_client

        # Mock Pass 1: Word Analysis
        mock_p1_response = MagicMock()
        mock_p1_response.text = '{"words": [{"word": "antiquity", "dictionary_meaning": "ancient times", "contextual_meaning": "the classical era of Greece and Rome", "confidence": 0.95}]}'
        
        # Mock Pass 2: Background Knowledge
        mock_p2_response = MagicMock()
        mock_p2_response.text = '{"background": [{"title": "Ancient Philosophy", "what_it_is": "Philosophical thought from Greece/Rome", "why_it_matters": "Contextualizes Nietzsche\'s critique", "confidence": 0.90}]}'
        
        # Mock Pass 3: Walkthrough
        mock_p3_response = MagicMock()
        mock_p3_response.text = '{"walkthrough": "This paragraph explains the goals of ancient philosophers.", "role_in_book": "Sets up the historical framing.", "confidence": 0.88}'
        
        # Mock Pass 4: Difficulty
        mock_p4_response = MagicMock()
        mock_p4_response.text = '{"difficulty": "Moderate", "confidence": 0.92}'

        # Setup side effects for the mock client model generate_content calls
        mock_client.models.generate_content.side_effect = [
            mock_p1_response, mock_p2_response, mock_p3_response, mock_p4_response,  # Paragraph 1 passes
            mock_p1_response, mock_p2_response, mock_p3_response, mock_p4_response   # Paragraph 2 passes
        ]

        # 2. Add a pending book to the DB
        test_book = Book(
            title="Verification Test Book",
            author="Test Author",
            file_path=str(self.pdf_path.resolve()),
            status="pending"
        )
        self.session.add(test_book)
        self.session.commit()
        book_id = test_book.id

        try:
            # 3. Run the background compilation task
            compile_book_background(book_id)

            # 4. Refresh book and verify state
            self.session.expire_all()
            book = self.session.get(Book, book_id)
            self.assertEqual(book.status, "completed")
            self.assertEqual(book.total_paragraphs, 2)

            # Check compilation progress record
            progress = self.session.query(CompilationProgress).filter_by(book_id=book_id).first()
            self.assertIsNotNone(progress)
            self.assertTrue(progress.completed)
            self.assertEqual(progress.current_paragraph, 2)

            # Verify paragraphs are stored
            paragraphs = self.session.query(Paragraph).filter_by(book_id=book_id).order_by(Paragraph.paragraph_number).all()
            self.assertEqual(len(paragraphs), 2)
            self.assertEqual(paragraphs[0].difficulty, "Moderate")

            # Verify annotations
            p1 = paragraphs[0]
            self.assertEqual(len(p1.word_meanings), 1)
            self.assertEqual(p1.word_meanings[0].word, "antiquity")
            
            self.assertEqual(len(p1.background_knowledge), 1)
            self.assertEqual(p1.background_knowledge[0].title, "Ancient Philosophy")
            
            self.assertIsNotNone(p1.walkthrough)
            self.assertEqual(p1.walkthrough.role_in_book, "Sets up the historical framing.")

            print("All verification assertions passed successfully!")
            
        finally:
            # Clean up the test book record from database
            book = self.session.get(Book, book_id)
            if book:
                self.session.delete(book)
                self.session.commit()


if __name__ == "__main__":
    unittest.main()
