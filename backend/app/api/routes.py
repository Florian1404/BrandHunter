from fastapi import APIRouter
from fastapi.responses import PlainTextResponse
from app.models.schemas import HuntRequest, HuntResponse, ExploreRequest, ExploreResponse
from app.services.hunter import run_hunt
from app.services.explorer import explore
from app.services.csv_export import results_to_csv

router = APIRouter()

@router.post("/hunt", response_model=HuntResponse)
def hunt(request: HuntRequest):
    return run_hunt(request)

@router.post("/explore", response_model=ExploreResponse)
def semantic_explore(request: ExploreRequest):
    return explore(request)

@router.post("/hunt.csv", response_class=PlainTextResponse)
def hunt_csv(request: HuntRequest):
    response = run_hunt(request)
    return PlainTextResponse(
        content=results_to_csv(response.results),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=brandhunter_results.csv"},
    )
