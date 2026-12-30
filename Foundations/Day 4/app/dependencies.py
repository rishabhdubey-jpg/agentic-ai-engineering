from dataclasses import dataclass
from fastapi import Depends, Query
from app.repository import InMemoryNoteRepository
from app.service import NoteService

_note_repo = InMemoryNoteRepository()


def get_note_repository() -> InMemoryNoteRepository:
    return _note_repo


def get_note_service(
    repo: InMemoryNoteRepository = Depends(get_note_repository),
) -> NoteService:
    return NoteService(repo)


@dataclass
class NoteQueryParams:
    limit: int = Query(default=10, ge=1, le=100)
    offset: int = Query(default=0, ge=0)
    tag: str | None = Query(default=None)
    search: str | None = Query(default=None)
    is_pinned: bool | None = Query(default=None)