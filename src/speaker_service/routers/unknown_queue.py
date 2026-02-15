"""Unknown speaker queue router."""
from typing import Annotated
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

router = APIRouter()

class UnknownSpeakerResponse(BaseModel):
    id: UUID
    transcription_id: UUID
    audio_sample_url: str
    duration_ms: int
    suggested_matches: list[dict]
    status: str
    created_at: str

class IdentifyUnknownRequest(BaseModel):
    identified_as_speaker_id: UUID
    create_new_speaker: bool = False
    new_speaker_name: str | None = None

@router.get("/", response_model=list[UnknownSpeakerResponse])
async def list_unknown_speakers(
    status: str | None = None,
    skip: int = 0,
    limit: int = 100
):
    """List unknown speakers awaiting identification."""
    return []

@router.get("/{unknown_speaker_id}", response_model=UnknownSpeakerResponse)
async def get_unknown_speaker(unknown_speaker_id: UUID):
    """Get details of an unknown speaker."""
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented")

@router.post("/{unknown_speaker_id}/identify")
async def identify_unknown_speaker(
    unknown_speaker_id: UUID,
    request: IdentifyUnknownRequest
):
    """Identify an unknown speaker."""
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented")

@router.post("/{unknown_speaker_id}/dismiss")
async def dismiss_unknown_speaker(unknown_speaker_id: UUID):
    """Dismiss an unknown speaker from the queue."""
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented")
