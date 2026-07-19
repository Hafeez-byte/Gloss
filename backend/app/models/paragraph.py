from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, Index, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Paragraph(Base):
    __tablename__ = "paragraphs"
    __table_args__ = (
        Index("ix_paragraphs_book_paragraph_number", "book_id", "paragraph_number"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.id"), index=True)
    chapter: Mapped[str | None] = mapped_column(String, nullable=True)
    paragraph_number: Mapped[int] = mapped_column(Integer)
    page_number: Mapped[int | None] = mapped_column(Integer, nullable=True)
    text: Mapped[str] = mapped_column(Text)
    difficulty: Mapped[str | None] = mapped_column(String, nullable=True)
    difficulty_confidence: Mapped[float | None] = mapped_column(Float, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    book: Mapped["Book"] = relationship(back_populates="paragraphs")
    word_meanings: Mapped[list["WordMeaning"]] = relationship(
        back_populates="paragraph", cascade="all, delete-orphan"
    )
    background_knowledge: Mapped[list["BackgroundKnowledge"]] = relationship(
        back_populates="paragraph", cascade="all, delete-orphan"
    )
    walkthrough: Mapped["Walkthrough | None"] = relationship(
        back_populates="paragraph", cascade="all, delete-orphan", uselist=False
    )
