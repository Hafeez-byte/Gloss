from pathlib import Path
from uuid import uuid4

import fitz
from fastapi import HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.core.storage import COVER_DIRECTORY, PDF_DIRECTORY, ensure_storage_directories
from app.models.book import Book


SUPPORTED_COVER_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}


async def import_pdf(upload: UploadFile, database_session: Session) -> Book:
    """Store a PDF and persist the metadata available before compilation."""
    original_filename = upload.filename or ""
    if Path(original_filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please choose a PDF file.",
        )

    ensure_storage_directories()
    file_identifier = uuid4().hex
    pdf_path = PDF_DIRECTORY / f"{file_identifier}.pdf"
    cover_path: Path | None = None

    try:
        await _save_upload(upload, pdf_path)
        metadata = _extract_pdf_metadata(pdf_path, original_filename)
        cover_path = _extract_cover(pdf_path, file_identifier)

        book = Book(
            title=metadata.title,
            author=metadata.author,
            cover_path=cover_path.name if cover_path else None,
            file_path=str(pdf_path),
            total_pages=metadata.total_pages,
            total_paragraphs=None,
            status="pending",
        )
        database_session.add(book)
        database_session.commit()
        database_session.refresh(book)
        return book
    except HTTPException:
        _remove_file(pdf_path)
        if cover_path:
            _remove_file(cover_path)
        raise
    except (fitz.FileDataError, fitz.EmptyFileError, RuntimeError, ValueError) as error:
        database_session.rollback()
        _remove_file(pdf_path)
        if cover_path:
            _remove_file(cover_path)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The uploaded file is not a readable PDF.",
        ) from error
    except Exception:
        database_session.rollback()
        _remove_file(pdf_path)
        if cover_path:
            _remove_file(cover_path)
        raise
    finally:
        await upload.close()


class PDFMetadata:
    def __init__(self, title: str, author: str | None, total_pages: int) -> None:
        self.title = title
        self.author = author
        self.total_pages = total_pages


async def _save_upload(upload: UploadFile, destination: Path) -> None:
    with destination.open("wb") as destination_file:
        while chunk := await upload.read(1024 * 1024):
            destination_file.write(chunk)


def _extract_pdf_metadata(pdf_path: Path, original_filename: str) -> PDFMetadata:
    with fitz.open(pdf_path) as document:
        if not document.is_pdf or document.page_count == 0:
            raise ValueError("The document is not a PDF with readable pages.")

        document_metadata = document.metadata or {}
        title = _clean_metadata_value(document_metadata.get("title"))
        author = _clean_metadata_value(document_metadata.get("author"))
        return PDFMetadata(
            title=title or Path(original_filename).stem,
            author=author,
            total_pages=document.page_count,
        )


def _extract_cover(pdf_path: Path, file_identifier: str) -> Path | None:
    """Save the largest browser-compatible embedded image from the first page."""
    with fitz.open(pdf_path) as document:
        first_page = document.load_page(0)
        images = first_page.get_images(full=True)
        candidates = sorted(images, key=lambda image: image[2] * image[3], reverse=True)

        for image in candidates:
            extracted_image = document.extract_image(image[0])
            extension = extracted_image.get("ext", "").lower()
            if extension not in SUPPORTED_COVER_EXTENSIONS:
                continue

            cover_path = COVER_DIRECTORY / f"{file_identifier}.{extension}"
            cover_path.write_bytes(extracted_image["image"])
            return cover_path

    return None


def _clean_metadata_value(value: str | None) -> str | None:
    if not value:
        return None
    clean_value = " ".join(value.split())
    return clean_value or None


def _remove_file(path: Path) -> None:
    if path.exists():
        path.unlink()
