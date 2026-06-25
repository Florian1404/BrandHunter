from pydantic import BaseModel, Field

class ImportRequest(BaseModel):
    language: str = "en"
    limit: int = Field(default=500, ge=1, le=10000)
    source_url: str | None = None
    dry_run: bool = False

class ImportResult(BaseModel):
    source: str
    language: str
    scanned: int
    imported: int
    skipped: int
    errors: list[str] = []
