from datetime import datetime, timezone
from app.schemas import NoteCreate, NoteResponse, NoteUpdate


class InMemoryNoteRepository:
    def __init__(self) -> None:
        self._notes: dict[int, NoteResponse] = {}
        self._next_id: int = 1

    def create(self, payload: NoteCreate) -> NoteResponse:
        now = datetime.now(timezone.utc)
        note = NoteResponse(
            id=self._next_id,
            title=payload.title,
            content=payload.content,
            tags=payload.tags,
            is_pinned=payload.is_pinned,
            created_at=now,
            updated_at=now,
        )
        self._notes[self._next_id] = note
        self._next_id += 1
        return note

    def get_all(self) -> list[NoteResponse]:
        return list(self._notes.values())

    def get_by_id(self, note_id: int) -> NoteResponse | None:
        return self._notes.get(note_id)

    def replace(self, note_id: int, payload: NoteCreate) -> NoteResponse | None:
        existing = self._notes.get(note_id)
        if not existing:
            return None

        updated = NoteResponse(
            id=note_id,
            title=payload.title,
            content=payload.content,
            tags=payload.tags,
            is_pinned=payload.is_pinned,
            created_at=existing.created_at,
            updated_at=datetime.now(timezone.utc),
        )
        self._notes[note_id] = updated
        return updated

    def patch(self, note_id: int, payload: NoteUpdate) -> NoteResponse | None:
        existing = self._notes.get(note_id)
        if not existing:
            return None

        # Only grab fields the client actually sent
        updates = payload.model_dump(exclude_unset=True)
        updated_data = existing.model_dump() | updates | {"updated_at": datetime.now(timezone.utc)}
        updated = NoteResponse(**updated_data)
        self._notes[note_id] = updated
        return updated

    def delete(self, note_id: int) -> bool:
        return self._notes.pop(note_id, None) is not None