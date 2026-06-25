from pydantic import BaseModel, Field
from typing import List, Dict

class HuntRequest(BaseModel):
    concepts: List[str] = Field(default_factory=lambda: ["orientation", "trust"])
    languages: List[str] = Field(default_factory=lambda: ["de", "en", "it", "es", "nordic", "greek", "celtic"])
    tlds: List[str] = Field(default_factory=lambda: ["de", "com", "tech", "eu", "io"])
    max_candidates: int = Field(default=100, ge=1, le=1000)
    include_suffixes: bool = True
    include_compounds: bool = True

class ExploreRequest(BaseModel):
    concept: str = "orientation"
    languages: List[str] = Field(default_factory=lambda: ["de", "en", "it", "es", "nordic", "greek", "celtic"])

class SemanticNode(BaseModel):
    word: str
    language: str
    origin: str
    meanings: List[str]
    categories: List[str]

class ExploreResponse(BaseModel):
    count: int
    nodes: List[SemanticNode]

class DomainResult(BaseModel):
    domain: str
    status: str

class BrandCandidate(BaseModel):
    name: str
    slug: str
    origin: str
    meanings: List[str]
    categories: List[str]
    score: int
    verdict: str
    notes: List[str]
    domains: List[DomainResult]
    research_links: Dict[str, str]

class HuntResponse(BaseModel):
    count: int
    results: List[BrandCandidate]
