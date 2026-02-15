"""Speaker Service - Speaker profile management and identification.

This service:
- Manages speaker profiles and embeddings
- Performs speaker identification via similarity search
- Handles unknown speaker queue
- Provides speaker CRUD operations
"""

from contextlib import asynccontextmanager
from typing import AsyncGenerator

import structlog
from fastapi import FastAPI

from speaker_service.config import get_settings
from speaker_service.database import Database
from speaker_service.routers import profiles, identification, unknown_queue

logger = structlog.get_logger()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator:
    """Application lifespan manager."""
    settings = get_settings()
    
    logger.info("speaker_service.starting", version="0.1.0")
    
    # Initialize database
    app.state.db = Database(settings.database_url)
    await app.state.db.connect()
    
    logger.info("speaker_service.startup_complete")
    
    yield
    
    logger.info("speaker_service.shutting_down")
    await app.state.db.disconnect()
    logger.info("speaker_service.shutdown_complete")


app = FastAPI(
    title="Speaker Service",
    description="Speaker profile management and identification",
    version="0.1.0",
    lifespan=lifespan,
)

# Include routers
app.include_router(profiles.router, prefix="/api/v1/speakers", tags=["Speakers"])
app.include_router(identification.router, prefix="/api/v1/identify", tags=["Identification"])
app.include_router(unknown_queue.router, prefix="/api/v1/unknown-speakers", tags=["Unknown Speakers"])


@app.get("/health")
async def health():
    """Health check."""
    return {"status": "healthy"}
