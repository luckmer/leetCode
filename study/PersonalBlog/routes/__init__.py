from .admin import admin_router
from .articles import router as articles_router

__all__ = [
    "admin_router",
    "articles_router",
]
