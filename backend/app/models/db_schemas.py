from pydantic import BaseModel, Field


class WordCreate(BaseModel):
    word: str
    language: str = "de"
    origin: str | None = None
    pronunciation: str | None = None
    description: str | None = None
    meanings: list[str] = Field(default_factory=list)
    categories: list[str] = Field(default_factory=list)
    emotions: dict[str, float] = Field(default_factory=dict)
    sources: list[str] = Field(default_factory=list)


class WordUpdate(WordCreate):
    pass


class WordOut(BaseModel):
    id: int
    word: str
    slug: str
    language: str
    origin: str | None = None
    pronunciation: str | None = None
    description: str | None = None
    meanings: list[str] = Field(default_factory=list)
    categories: list[str] = Field(default_factory=list)
    emotions: dict[str, float] = Field(default_factory=dict)
    sources: list[str] = Field(default_factory=list)


class WordList(BaseModel):
    count: int
    results: list[WordOut]
