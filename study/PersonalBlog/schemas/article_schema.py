from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class ArticleSchema(BaseModel):
    id: int
    title: str
    content: str
    category: str
    createdAt: datetime
    updatedAt: datetime


class ArticleContent(ArticleSchema):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )
    title: str = Field(min_length=3, max_length=200)
    content: str = Field(min_length=1, max_length=50_000)
    published_at: date
