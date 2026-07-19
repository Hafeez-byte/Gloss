from datetime import datetime

from pydantic import BaseModel, ConfigDict


class BookResponse(BaseModel):
    id: int
    title: str
    author: str | None
    total_pages: int | None
    total_paragraphs: int | None
    status: str | None
    cover_url: str | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
