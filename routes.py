from fastapi import APIRouter # pyright: ignore[reportMissingImports]
import app.models.schemas
from app.services.fact_checker import check_fact_pipeline

router = APIRouter()

@router.get("/")
def root():
    return {"status": "API Running 🚀"}

@router.post("/check")
def check(news: app.models.schemas.NewsRequest):
    return check_fact_pipeline(news.text)