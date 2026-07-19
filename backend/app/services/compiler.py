import logging
import time
from pathlib import Path
from typing import List, Literal

from google.genai import types
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.core.config import get_settings
from app.services.gemini import get_gemini_client
from app.services.paragraph_extractor import extract_paragraphs
from app.models.book import Book
from app.models.paragraph import Paragraph
from app.models.compilation_progress import CompilationProgress
from app.models.annotation import WordMeaning, BackgroundKnowledge, Walkthrough

from pydantic import BaseModel, Field

# Logger configuration
logger = logging.getLogger("gloss.compiler")
logger.setLevel(logging.INFO)

DEFAULT_GEMINI_MODEL = "gemini-flash-lite-latest"

# ==========================================
# 1. Pydantic Response Schemas for Gemini API
# ==========================================

class WordMeaningItem(BaseModel):
    word: str = Field(description="The word or phrase to explain.")
    dictionary_meaning: str = Field(description="Dictionary definition of the word.")
    contextual_meaning: str = Field(description="Meaning of the word specifically within the context of the current paragraph.")
    confidence: float = Field(description="Confidence rating of the definition from 0.0 to 1.0.")

class WordMeaningsResponse(BaseModel):
    words: List[WordMeaningItem] = Field(default=[], description="List of word explanations.")


class BackgroundItem(BaseModel):
    title: str = Field(description="The concept name (e.g. 'Categorical Imperative').")
    what_it_is: str = Field(description="A concise explanation of what this concept is.")
    why_it_matters: str = Field(description="One or two sentences connecting the concept back to this paragraph.")
    confidence: float = Field(description="Confidence rating from 0.0 to 1.0.")

class BackgroundKnowledgeResponse(BaseModel):
    background: List[BackgroundItem] = Field(default=[], description="List of required background concepts.")


class WalkthroughResponse(BaseModel):
    walkthrough: str = Field(description="Explanation of the author's reasoning (120-180 words). Focus on claim, reasoning, development, and connections.")
    role_in_book: str = Field(description="Exactly one sentence describing why this paragraph exists in the overall structure of the book.")
    confidence: float = Field(description="Confidence rating from 0.0 to 1.0.")


class DifficultyResponse(BaseModel):
    difficulty: Literal["Easy", "Moderate", "Hard"] = Field(description="Estimated paragraph difficulty level.")
    confidence: float = Field(description="Confidence rating from 0.0 to 1.0.")


# ==========================================
# 2. Helper function to call Gemini with retry
# ==========================================

def _call_gemini_with_retry(client, prompt: str, schema, max_retries: int = 3):
    """
    Sends request to Google Gemini with exponential backoff.
    Specifies response schema to guarantee structured JSON output.
    """
    backoff = 2
    for attempt in range(max_retries):
        try:
            # Use the configured default Gemini model for text generation
            response = client.models.generate_content(
                model=DEFAULT_GEMINI_MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=schema,
                    temperature=0.1,
                ),
            )
            if not response.text:
                raise ValueError("Empty response received from Gemini.")
            
            # Validate response schema
            validated = schema.model_validate_json(response.text)
            return validated
        except Exception as e:
            logger.warning(f"Gemini API attempt {attempt + 1} failed: {e}")
            if attempt == max_retries - 1:
                raise
            time.sleep(backoff)
            backoff *= 2


# ==========================================
# 3. Main Background Compilation Task
# ==========================================

def compile_book_background(book_id: int) -> None:
    """
    Background worker task to parse PDF paragraphs and run Gemini compilation passes.
    Handles exceptions, rate limits, and allows resumes from the database state.
    """
    session: Session = SessionLocal()
    
    try:
        book = session.get(Book, book_id)
        if not book:
            logger.error(f"Book with ID {book_id} not found.")
            return

        # 1. Update book status to compiling
        book.status = "compiling"
        session.commit()

        # Initialize progress record
        progress = session.query(CompilationProgress).filter_by(book_id=book.id).first()
        if not progress:
            progress = CompilationProgress(
                book_id=book.id,
                current_paragraph=1,
                completed=False
            )
            session.add(progress)
            session.commit()

        # 2. Extract paragraphs if they don't exist yet
        db_paragraphs = session.query(Paragraph).filter_by(book_id=book.id).order_by(Paragraph.paragraph_number).all()
        if not db_paragraphs:
            logger.info(f"Extracting paragraphs for book {book.title} (ID {book.id})...")
            if not book.file_path or not Path(book.file_path).exists():
                raise FileNotFoundError(f"Book PDF file is missing at '{book.file_path}'.")
            extracted = extract_paragraphs(Path(book.file_path))
            if not extracted:
                raise ValueError("No paragraphs could be extracted from this PDF.")
            db_paragraphs = []
            for idx, p in enumerate(extracted):
                db_p = Paragraph(
                    book_id=book.id,
                    chapter=p.chapter,
                    paragraph_number=idx + 1,
                    page_number=p.page_number,
                    text=p.text
                )
                db_paragraphs.append(db_p)

            session.add_all(db_paragraphs)
            session.commit()

            # Refresh and sort paragraphs
            db_paragraphs = session.query(Paragraph).filter_by(book_id=book.id).order_by(Paragraph.paragraph_number).all()
            
            # Update book count
            book.total_paragraphs = len(db_paragraphs)
            session.commit()

        total_paragraphs = len(db_paragraphs)
        logger.info(f"Starting compilation loop for book ID {book.id}. Total paragraphs: {total_paragraphs}")

        # Get Gemini Client
        client = get_gemini_client()

        # 3. Compilation loop
        # Python index is progress.current_paragraph - 1
        start_idx = max(0, (progress.current_paragraph or 1) - 1)
        
        for p_idx in range(start_idx, total_paragraphs):
            current_p = db_paragraphs[p_idx]
            logger.info(f"Compiling paragraph {p_idx + 1}/{total_paragraphs} for book {book_id}")

            # Update progress record
            progress.current_paragraph = p_idx + 1
            session.commit()

            # Construct context window: N-2, N-1, N, N+1, N+2
            context_start = max(0, p_idx - 2)
            context_end = min(total_paragraphs, p_idx + 3)
            context_slice = db_paragraphs[context_start:context_end]

            context_str = ""
            for cp in context_slice:
                if cp.id == current_p.id:
                    label = "CURRENT PARAGRAPH TO ANNOTATE"
                else:
                    label = f"NEIGHBORING PARAGRAPH (Offset {cp.paragraph_number - current_p.paragraph_number})"
                
                context_str += f"--- {label} (Page {cp.page_number}) ---\n{cp.text}\n\n"

            # Execute compilation passes
            progress.current_pass = 1
            session.commit()
            pass1_prompt = f"Analyze the CURRENT paragraph.\n\nUsing the neighboring paragraphs only for context, identify uncommon words that deserve explanation.\n\nFor each word provide:\n- dictionary meaning\n- contextual meaning in this paragraph\n- confidence score\n\nContext:\n{context_str}"
            word_analysis: WordMeaningsResponse = _call_gemini_with_retry(
                client, pass1_prompt, WordMeaningsResponse
            )
 
            progress.current_pass = 2
            session.commit()
            pass2_prompt = f"Identify only the concepts that are genuinely required to understand this paragraph.\n\nAssume the reader has general knowledge but no philosophy background.\n\nEach concept must contain:\nWhat it is.\nWhy it matters in this paragraph.\n\nKeep explanations concise.\n\nContext:\n{context_str}"
            bg_knowledge: BackgroundKnowledgeResponse = _call_gemini_with_retry(
                client, pass2_prompt, BackgroundKnowledgeResponse
            )
 
            progress.current_pass = 3
            session.commit()
            pass3_prompt = f"Write a walkthrough explaining the author's reasoning.\n\nDo not redefine background concepts.\n\nDo not explain vocabulary.\n\nFocus on:\n- claim\n- reasoning\n- development\n- connection to nearby paragraphs\n\nEnd with exactly one sentence describing the Role in the Book.\n\nContext:\n{context_str}"
            walkthrough: WalkthroughResponse = _call_gemini_with_retry(
                client, pass3_prompt, WalkthroughResponse
            )
 
            progress.current_pass = 4
            session.commit()
            pass4_prompt = f"Estimate the difficulty of this paragraph for the target reader.\n\nReturn only one of:\nEasy\nModerate\nHard\n\nContext:\n{context_str}"
            difficulty_rating: DifficultyResponse = _call_gemini_with_retry(
                client, pass4_prompt, DifficultyResponse
            )

            # 4. Save annotations in database (delete existing ones for idempotence/retry safety)
            session.query(WordMeaning).filter_by(paragraph_id=current_p.id).delete()
            session.query(BackgroundKnowledge).filter_by(paragraph_id=current_p.id).delete()
            session.query(Walkthrough).filter_by(paragraph_id=current_p.id).delete()
            session.commit()

            # Store Word Meanings
            for w in getattr(word_analysis, 'words', []):
                meaning = WordMeaning(
                    paragraph_id=current_p.id,
                    word=w.word,
                    dictionary_meaning=w.dictionary_meaning,
                    contextual_meaning=w.contextual_meaning,
                    confidence=w.confidence
                )
                session.add(meaning)

            # Store Background Concepts
            for bg in getattr(bg_knowledge, 'background', []):
                concept = BackgroundKnowledge(
                    paragraph_id=current_p.id,
                    title=bg.title,
                    what_it_is=bg.what_it_is,
                    why_it_matters=bg.why_it_matters,
                    confidence=bg.confidence
                )
                session.add(concept)

            # Store Walkthrough
            wt = Walkthrough(
                paragraph_id=current_p.id,
                content=walkthrough.walkthrough,
                role_in_book=walkthrough.role_in_book,
                confidence=walkthrough.confidence
            )
            session.add(wt)

            # Store Paragraph-level attributes
            current_p.difficulty = difficulty_rating.difficulty
            current_p.difficulty_confidence = difficulty_rating.confidence

            session.commit()

        # 5. Mark completion
        book.status = "completed"
        progress.completed = True
        session.commit()
        logger.info(f"Compilation for book {book.title} (ID {book_id}) finished successfully.")

    except Exception as e:
        session.rollback()
        logger.exception(f"Compilation task failed for book ID {book_id}: {e}")
        try:
            # Mark book compilation as failed
            book = session.get(Book, book_id)
            if book:
                book.status = "failed"
                session.commit()
        except Exception as db_err:
            logger.error(f"Failed to set status to failed: {db_err}")
    finally:
        session.close()
