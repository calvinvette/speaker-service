"""Speaker profile router."""
from typing import Annotated
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

router = APIRouter()

class SpeakerCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    metadata: dict = Field(default_factory=dict)

class SpeakerUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=255)
    metadata: dict | None = None

class SpeakerResponse(BaseModel):
    id: UUID
    name: str
    speaker_type: str
    voice_samples: list[str]
    metadata: dict
    created_at: str

@router.post("/", response_model=SpeakerResponse, status_code=status.HTTP_201_CREATED)
async def create_speaker(speaker: SpeakerCreate):
    """Create a new speaker profile."""
    # TODO: Implement
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented")

@router.get("/", response_model=list[SpeakerResponse])
async def list_speakers(skip: int = 0, limit: int = 100):
    """List all speaker profiles."""
    return []

@router.get("/{speaker_id}", response_model=SpeakerResponse)
async def get_speaker(speaker_id: UUID):
    """Get a specific speaker profile."""
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented")

@router.put("/{speaker_id}", response_model=SpeakerResponse)
async def update_speaker(speaker_id: UUID, speaker: SpeakerUpdate):
    """Update a speaker profile."""
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented")

@router.delete("/{speaker_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_speaker(speaker_id: UUID):
    """Delete a speaker profile."""
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented")
