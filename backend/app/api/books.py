import os
import logging
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status, BackgroundTasks
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.book import Book
from app.models.paragraph import Paragraph
from app.models.compilation_progress import CompilationProgress
from app.schemas.book import BookResponse
from app.schemas.compilation import CompilationStatusResponse
from app.schemas.paragraph import ParagraphDetailResponse, ParagraphSummaryResponse
from app.services.book_import import import_pdf
from app.services.compiler import compile_book_background
from app.services.gemini import get_gemini_client


router = APIRouter(tags=["books"])
logger = logging.getLogger("gloss.api")


def book_response(book: Book) -> BookResponse:
    return BookResponse(
        id=book.id,
        title=book.title,
        author=book.author,
        total_pages=book.total_pages,
        total_paragraphs=book.total_paragraphs,
        status=book.status,
        cover_url=f"/covers/{book.cover_path}" if book.cover_path else None,
        created_at=book.created_at,
        updated_at=book.updated_at,
    )


@router.post("/upload", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
async def upload_book(
    file: UploadFile = File(...), database_session: Session = Depends(get_db)
) -> BookResponse:
    book = await import_pdf(file, database_session)
    return book_response(book)


@router.get("/books", response_model=list[BookResponse])
def list_books(database_session: Session = Depends(get_db)) -> list[BookResponse]:
    books = database_session.scalars(
        select(Book).order_by(Book.created_at.desc(), Book.id.desc())
    ).all()
    return [book_response(book) for book in books]


@router.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: int, database_session: Session = Depends(get_db)) -> BookResponse:
    book = database_session.get(Book, book_id)
    if book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found.")
    return book_response(book)


@router.get("/books/{book_id}/paragraphs", response_model=list[ParagraphSummaryResponse])
def list_book_paragraphs(book_id: int, database_session: Session = Depends(get_db)) -> list[ParagraphSummaryResponse]:
    book = database_session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found.")

    paragraphs = database_session.scalars(
        select(Paragraph)
        .filter_by(book_id=book_id)
        .order_by(Paragraph.paragraph_number)
    ).all()

    return [ParagraphSummaryResponse.from_orm(paragraph) for paragraph in paragraphs]


@router.get("/books/{book_id}/paragraphs/{paragraph_number}", response_model=ParagraphDetailResponse)
def get_book_paragraph(
    book_id: int,
    paragraph_number: int,
    database_session: Session = Depends(get_db),
) -> ParagraphDetailResponse:
    paragraph = database_session.scalars(
        select(Paragraph)
        .filter_by(book_id=book_id, paragraph_number=paragraph_number)
    ).one_or_none()

    if not paragraph:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Paragraph not found.")

    return ParagraphDetailResponse(
        paragraph=paragraph,
        word_meanings=paragraph.word_meanings,
        background_knowledge=paragraph.background_knowledge,
        walkthrough=paragraph.walkthrough,
        difficulty=paragraph.difficulty,
    )


@router.post("/compile/{book_id}", status_code=status.HTTP_202_ACCEPTED)
async def compile_book(
    book_id: int,
    background_tasks: BackgroundTasks,
    database_session: Session = Depends(get_db)
):
    book = database_session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found.")

    if book.status == "compiling":
        return {"status": "compiling", "message": "Book is already compiling."}

    if book.status == "completed":
        return {"status": "completed", "message": "Book is already compiled."}

    try:
        get_gemini_client()
    except RuntimeError as error:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(error))

    book.status = "compiling"
    database_session.commit()

    background_tasks.add_task(compile_book_background, book_id)
    return {"status": "compiling", "message": "Compilation started in the background."}


@router.get("/status/{book_id}", response_model=CompilationStatusResponse)
def get_compilation_status(
    book_id: int, database_session: Session = Depends(get_db)
) -> CompilationStatusResponse:
    book = database_session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found.")
        
    progress = database_session.query(CompilationProgress).filter_by(book_id=book_id).first()
    
    total_paragraphs = book.total_paragraphs or 0
    current_paragraph = progress.current_paragraph if progress else 0
    current_pass = progress.current_pass if progress else None
    completed = progress.completed if progress else False
    failed = (book.status == "failed")
    
    percentage = 0.0
    if total_paragraphs > 0:
        if completed:
            percentage = 100.0
        else:
            # Estimate percentage based on current paragraph in progress
            percentage = min(100.0, max(0.0, ((current_paragraph - 1) / total_paragraphs) * 100.0))
            
    return CompilationStatusResponse(
        book_id=book_id,
        current_pass=current_pass,
        current_paragraph=current_paragraph,
        total_paragraphs=total_paragraphs,
        completed=completed,
        failed=failed,
        percentage=round(percentage, 2)
    )


@router.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, database_session: Session = Depends(get_db)):
    book = database_session.get(Book, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found.")
        
    # Delete local PDF file
    if book.file_path and os.path.exists(book.file_path):
        try:
            os.remove(book.file_path)
        except Exception as e:
            logger.error(f"Error removing PDF file {book.file_path}: {e}")
            
    # Delete cover file
    if book.cover_path:
        from app.core.storage import COVER_DIRECTORY
        cover_file = COVER_DIRECTORY / book.cover_path
        if cover_file.exists():
            try:
                cover_file.unlink()
            except Exception as e:
                logger.error(f"Error removing cover file {book.cover_path}: {e}")
                
    database_session.delete(book)
    database_session.commit()


@router.get("/paragraph/{paragraph_id}", response_model=ParagraphDetailResponse)
def get_paragraph(
    paragraph_id: int, database_session: Session = Depends(get_db)
) -> ParagraphDetailResponse:
    paragraph = database_session.get(Paragraph, paragraph_id)
    if not paragraph:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Paragraph not found.")
        
    return ParagraphDetailResponse(
        paragraph=paragraph,
        word_meanings=paragraph.word_meanings,
        background_knowledge=paragraph.background_knowledge,
        walkthrough=paragraph.walkthrough,
        difficulty=paragraph.difficulty
    )

