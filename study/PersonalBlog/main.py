from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import db
from routes import admin_router, articles_router

load_dotenv()


@asynccontextmanager
async def lifespan(_: FastAPI):
    db.connect()
    try:
        yield
    finally:
        db.close()


fastapi = FastAPI(lifespan=lifespan)


fastapi.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


fastapi.include_router(articles_router)
fastapi.include_router(admin_router)
