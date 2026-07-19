from pydantic import BaseModel, ConfigDict

class ParagraphResponse(BaseModel):
    id: int
    book_id: int
    chapter: str | None
    paragraph_number: int
    page_number: int | None
    text: str
    difficulty: str | None
    difficulty_confidence: float | None

    model_config = ConfigDict(from_attributes=True)

class WordMeaningSchema(BaseModel):
    word: str
    dictionary_meaning: str
    contextual_meaning: str
    confidence: float

    model_config = ConfigDict(from_attributes=True)

class BackgroundKnowledgeSchema(BaseModel):
    title: str
    what_it_is: str
    why_it_matters: str
    confidence: float

    model_config = ConfigDict(from_attributes=True)

class WalkthroughSchema(BaseModel):
    content: str
    role_in_book: str
    confidence: float

    model_config = ConfigDict(from_attributes=True)

class ParagraphSummaryResponse(BaseModel):
    id: int
    paragraph_number: int
    chapter: str | None
    page_number: int | None
    difficulty: str | None

    model_config = ConfigDict(from_attributes=True)


class ParagraphDetailResponse(BaseModel):
    paragraph: ParagraphResponse
    word_meanings: list[WordMeaningSchema]
    background_knowledge: list[BackgroundKnowledgeSchema]
    walkthrough: WalkthroughSchema | None
    difficulty: str | None
