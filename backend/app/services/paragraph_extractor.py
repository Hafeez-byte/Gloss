from pathlib import Path
import fitz

class ExtractedParagraph:
    def __init__(self, text: str, page_number: int, chapter: str | None = None) -> None:
        self.text = text
        self.page_number = page_number
        self.chapter = chapter

def extract_paragraphs(pdf_path: Path) -> list[ExtractedParagraph]:
    """
    Extracts structural paragraphs from a PDF using PyMuPDF blocks.
    Cleans up newlines, whitespace, and basic headers/footers.
    """
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found at {pdf_path}")

    paragraphs: list[ExtractedParagraph] = []
    current_chapter: str | None = None

    with fitz.open(pdf_path) as doc:
        for page_idx in range(len(doc)):
            page_num = page_idx + 1
            page = doc.load_page(page_idx)
            
            # Using get_text("blocks") extracts structural text paragraphs automatically
            blocks = page.get_text("blocks")
            
            # Sort blocks from top to bottom, then left to right to preserve reading order
            # block element structure: (x0, y0, x1, y1, "text", block_no, block_type)
            sorted_blocks = sorted(blocks, key=lambda b: (b[1], b[0]))
            
            for block in sorted_blocks:
                if len(block) >= 7 and block[6] == 0:  # block_type == 0 is text block
                    text = block[4].strip()
                    if not text:
                        continue
                    
                    # Basic cleanup of vertical noise (e.g. running headers/footers with simple digits)
                    if text.isdigit() or len(text) < 4:
                        continue
                        
                    # Detect simple Chapter markers (e.g., "Chapter 1", "CHAPTER I")
                    # This will act as our rudimentary chapter parser.
                    upper_text = text.upper()
                    if upper_text.startswith("CHAPTER") or upper_text.startswith("PART "):
                        current_chapter = " ".join(text.split())
                        continue  # We don't want the chapter heading itself to be a readable paragraph
                    
                    # Clean up lines inside the paragraph text: join words with single spaces
                    cleaned_text = " ".join(text.split())
                    
                    paragraphs.append(
                        ExtractedParagraph(
                            text=cleaned_text,
                            page_number=page_num,
                            chapter=current_chapter
                        )
                    )
                    
    return paragraphs
