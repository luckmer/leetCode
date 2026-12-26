import os
import secrets
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials

from database import db
from database.query import (
    delete_article_by_id,
    get_article_by_id,
    insert_article,
    update_article_by_id,
)
from schemas import ArticleSchema

security = HTTPBasic()

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
ArticleId = Annotated[int, Path(gt=0)]


def require_admin(
    credentials: Annotated[HTTPBasicCredentials, Depends(security)],
) -> str:

    if not ADMIN_USERNAME or not ADMIN_PASSWORD:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )

    username_ok = secrets.compare_digest(
        credentials.username.encode(),
        ADMIN_USERNAME.encode(),
    )
    password_ok = secrets.compare_digest(
        credentials.password.encode(), ADMIN_PASSWORD.encode()
    )

    if not (username_ok and password_ok):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )

    return credentials.username


admin_router = APIRouter(
    prefix="/v1/admin/articles",
    tags=["admin"],
    dependencies=[Depends(require_admin)],
)


def ensure_article_exists(article_id: int) -> None:
    if not db.fetch_one(get_article_by_id, (article_id,)):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Article does not exist",
        )


@admin_router.post("/", status_code=status.HTTP_201_CREATED)
def create_article(article: ArticleSchema):
    db.execute(
        insert_article,
        (
            article.title,
            article.content,
            article.category,
            article.createdAt,
            article.updatedAt,
        ),
    )


@admin_router.put("/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
def update_article(article_id: ArticleId, article: ArticleSchema):
    ensure_article_exists(article_id)
    db.execute(
        update_article_by_id,
        (
            article.title,
            article.content,
            article.category,
            article.updatedAt,
            article_id,
        ),
    )


@admin_router.delete("/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_article(article_id: ArticleId):
    ensure_article_exists(article_id)
    db.execute(delete_article_by_id, (article_id,))
