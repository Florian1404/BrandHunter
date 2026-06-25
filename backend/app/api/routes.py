from fastapi import APIRouter, HTTPException
from fastapi.responses import PlainTextResponse

from app.models.schemas import HuntRequest, HuntResponse
from app.models.db_schemas import WordCreate, WordUpdate, WordOut, WordList
from app.services.database import init_db
from app.services.seed_words import seed_words
from app.services.word_repository import create_word, update_word, get_word, list_words, delete_word
from app.services.hunter import run_hunt
from app.services.csv_export import results_to_csv
from app.api.import_routes import router as import_router



router = APIRouter()
router.include_router(import_router)


@router.post("/hunt", response_model=HuntResponse)
def hunt(request: HuntRequest):
    return run_hunt(request)


@router.post("/hunt.csv", response_class=PlainTextResponse)
def hunt_csv(request: HuntRequest):
    response = run_hunt(request)
    return PlainTextResponse(
        content=results_to_csv(response.results),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=brandhunter_results.csv"},
    )


@router.post("/db/init")
def db_init():
    init_db()
    return {"status": "ok"}


@router.post("/db/seed")
def db_seed():
    init_db()
    return seed_words()


@router.get("/words", response_model=WordList)
def words(q: str | None = None, limit: int = 200):
    results = list_words(q=q, limit=limit)
    return WordList(count=len(results), results=results)


@router.post("/words", response_model=WordOut)
def add_word(payload: WordCreate):
    try:
        return create_word(payload)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/words/{word_id}", response_model=WordOut)
def read_word(word_id: int):
    result = get_word(word_id)
    if not result:
        raise HTTPException(status_code=404, detail="word not found")
    return result


@router.put("/words/{word_id}", response_model=WordOut)
def edit_word(word_id: int, payload: WordUpdate):
    try:
        return update_word(word_id, payload)
    except KeyError:
        raise HTTPException(status_code=404, detail="word not found")
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.delete("/words/{word_id}")
def remove_word(word_id: int):
    delete_word(word_id)
    return {"status": "deleted"}
