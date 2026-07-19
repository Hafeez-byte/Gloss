from __future__ import annotations

from sqlalchemy import Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class WordMeaning(Base):
    __tablename__ = "word_meanings"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    paragraph_id: Mapped[int] = mapped_column(ForeignKey("paragraphs.id"), index=True)
    word: Mapped[str] = mapped_column(String)
    dictionary_meaning: Mapped[str] = mapped_column(Text)
    contextual_meaning: Mapped[str] = mapped_column(Text)
    confidence: Mapped[float] = mapped_column(Float)

    paragraph: Mapped["Paragraph"] = relationship(back_populates="word_meanings")


class BackgroundKnowledge(Base):
    __tablename__ = "background_knowledge"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    paragraph_id: Mapped[int] = mapped_column(ForeignKey("paragraphs.id"), index=True)
    title: Mapped[str] = mapped_column(String)
    what_it_is: Mapped[str] = mapped_column(Text)
    why_it_matters: Mapped[str] = mapped_column(Text)
    confidence: Mapped[float] = mapped_column(Float)

    paragraph: Mapped["Paragraph"] = relationship(back_populates="background_knowledge")


class Walkthrough(Base):
    __tablename__ = "walkthroughs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    paragraph_id: Mapped[int] = mapped_column(ForeignKey("paragraphs.id"), index=True)
    content: Mapped[str] = mapped_column(Text)
    role_in_book: Mapped[str] = mapped_column(Text)
    confidence: Mapped[float] = mapped_column(Float)

    paragraph: Mapped["Paragraph"] = relationship(back_populates="walkthrough")
