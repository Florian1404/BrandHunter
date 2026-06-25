from fastapi import APIRouter
from app.models.import_schemas import ImportRequest, ImportResult
from app.importers.wiktionary_simple import import_simple_words

router = APIRouter()

@router.post("/import/wiktionary-simple", response_model=ImportResult)
def import_wiktionary_simple(request: ImportRequest):
    return import_simple_words(request)
