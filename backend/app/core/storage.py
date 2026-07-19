from pathlib import Path

from app.core.config import PROJECT_DIRECTORY


BOOKS_DIRECTORY = PROJECT_DIRECTORY / "database" / "books"
PDF_DIRECTORY = BOOKS_DIRECTORY / "pdfs"
COVER_DIRECTORY = BOOKS_DIRECTORY / "covers"


def ensure_storage_directories() -> None:
    """Create the local directories used for imported book assets."""
    PDF_DIRECTORY.mkdir(parents=True, exist_ok=True)
    COVER_DIRECTORY.mkdir(parents=True, exist_ok=True)
