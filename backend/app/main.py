from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.books import router as books_router
from app.core.config import get_settings
from app.core.database import Base, engine
from app.core.storage import COVER_DIRECTORY, ensure_storage_directories
from app import models  # noqa: F401 - Registers SQLAlchemy models before table creation.


@asynccontextmanager
async def lifespan(_: FastAPI):
    ensure_storage_directories()
    Base.metadata.create_all(bind=engine)
    yield


settings = get_settings()
app = FastAPI(title="Gloss API", version="0.1.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
ensure_storage_directories()
app.mount("/covers", StaticFiles(directory=COVER_DIRECTORY), name="covers")
app.include_router(books_router)


@app.get("/health", tags=["system"])
async def health_check() -> dict[str, str]:
    """Confirm that the backend is running."""
    return {"status": "ok"}
