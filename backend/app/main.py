from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.api.routes import router
from app.frontend import render_index

app = FastAPI(
    title="BrandHunter AI",
    description="Semantic brand discovery and trademark research prefiltering.",
    version="0.1.0",
)

app.include_router(router, prefix="/api")

@app.get("/", response_class=HTMLResponse)
def root():
    return render_index()
