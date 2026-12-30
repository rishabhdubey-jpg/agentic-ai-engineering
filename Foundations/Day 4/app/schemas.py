from datetime import datetime
from pydantic import BaseModel, Field


class NoteCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=120)
    content: str = Field(..., min_length=1, max_length=5000)
    tags: list[str] = Field(default_factory=list)
    is_pinned: bool = False


class NoteUpdate(BaseModel):
    """Used for PATCH (partial update) — all fields are optional."""
    title: str | None = Field(default=None, min_length=1, max_length=120)
    content: str | None = Field(default=None, min_length=1, max_length=5000)
    tags: list[str] | None = None
    is_pinned: bool | None = None


class NoteResponse(NoteCreate):
    id: int
    created_at: datetime
    updated_at: datetime


class PaginatedNotesResponse(BaseModel):
    total: int
    limit: int
    offset: int
    items: list[NoteResponse]