from pydantic import BaseModel

class CompilationStatusResponse(BaseModel):
    book_id: int
    current_pass: int | None
    current_paragraph: int | None
    total_paragraphs: int | None
    completed: bool
    failed: bool
    percentage: float
