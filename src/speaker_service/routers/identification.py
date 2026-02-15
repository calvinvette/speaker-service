"""Speaker identification router."""
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

router = APIRouter()

class IdentifyRequest(BaseModel):
    embedding: list[float] = Field(..., description="256-dimensional Titanet embedding")
    top_k: int = Field(default=5, ge=1, le=20)

class MatchResult(BaseModel):
    speaker_id: str
    name: str
    similarity: float
    confidence: str

class IdentifyResponse(BaseModel):
    matches: list[MatchResult]
    best_match: MatchResult | None

@router.post("/", response_model=IdentifyResponse)
async def identify_speaker(request: IdentifyRequest):
    """Identify speaker by embedding similarity search."""
    # TODO: Implement pgvector similarity search
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented")

@router.post("/batch", response_model=list[IdentifyResponse])
async def identify_speakers_batch(requests: list[IdentifyRequest]):
    """Identify multiple speakers in batch."""
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented")
