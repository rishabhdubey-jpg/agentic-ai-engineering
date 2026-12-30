from fastapi import HTTPException, status
from app.repository import InMemoryNoteRepository
from app.schemas import NoteCreate, NoteResponse, NoteUpdate, PaginatedNotesResponse


class NoteService:
    def __init__(self, repo: InMemoryNoteRepository) -> None:
        self.repo = repo

    def create_note(self, payload: NoteCreate) -> NoteResponse:
        return self.repo.create(payload)

    def list_notes(
        self,
        limit: int,
        offset: int,
        tag: str | None = None,
        search: str | None = None,
        is_pinned: bool | None = None,
    ) -> PaginatedNotesResponse:
        notes = self.repo.get_all()

        if tag is not None:
            tag_lower = tag.lower()
            notes = [n for n in notes if any(t.lower() == tag_lower for t in n.tags)]

        if search is not None:
            q = search.lower()
            notes = [n for n in notes if q in n.title.lower() or q in n.content.lower()]

        if is_pinned is not None:
            notes = [n for n in notes if n.is_pinned == is_pinned]

        total = len(notes)
        paginated = notes[offset : offset + limit]

        return PaginatedNotesResponse(
            total=total,
            limit=limit,
            offset=offset,
            items=paginated,
        )

    def get_note(self, note_id: int) -> NoteResponse:
        note = self.repo.get_by_id(note_id)
        if not note:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Note with id {note_id} not found",
            )
        return note

    def replace_note(self, note_id: int, payload: NoteCreate) -> NoteResponse:
        updated = self.repo.replace(note_id, payload)
        if not updated:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Note with id {note_id} not found",
            )
        return updated

    def patch_note(self, note_id: int, payload: NoteUpdate) -> NoteResponse:
        updated = self.repo.patch(note_id, payload)
        if not updated:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Note with id {note_id} not found",
            )
        return updated

    def delete_note(self, note_id: int) -> None:
        deleted = self.repo.delete(note_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Note with id {note_id} not found",
            )