from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.api.routes import router
from app.frontend import render_index
from app.services.database import init_db

app = FastAPI(
    title="BrandHunter AI",
    description="Semantic brand discovery and trademark research prefiltering.",
    version="0.2.0",
)

app.include_router(router, prefix="/api")


@app.on_event("startup")
def startup_init_db():
    init_db()


@app.get("/", response_class=HTMLResponse)
def root():
    return render_index()
