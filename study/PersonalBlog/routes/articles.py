from fastapi import APIRouter, HTTPException

from database import db
from database.query import get_article_by_id, get_articles
from schemas import ArticleSchema

router = APIRouter(prefix="/v1/articles", tags=["articles"])


@router.get("/")
def articles() -> list[ArticleSchema]:
    rows = db.fetch_all(get_articles)
    return [ArticleSchema(**row) for row in rows]


@router.get("/{article_id}")
def get_article(article_id: int) -> ArticleSchema:
    row = db.fetch_one(get_article_by_id, (article_id,))
    if row is None:
        raise HTTPException(404, detail="Article not found")
    return ArticleSchema(**row)
