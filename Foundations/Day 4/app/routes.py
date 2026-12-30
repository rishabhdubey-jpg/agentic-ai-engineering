from fastapi import APIRouter, Depends, Path, status
from app.dependencies import NoteQueryParams, get_note_service
from app.schemas import NoteCreate, NoteResponse, NoteUpdate, PaginatedNotesResponse
from app.service import NoteService

router = APIRouter(prefix="/v1/notes", tags=["Notes"])


@router.post("", response_model=NoteResponse, status_code=status.HTTP_201_CREATED)
def create_note(
    payload: NoteCreate,
    service: NoteService = Depends(get_note_service),
) -> NoteResponse:
    return service.create_note(payload)


@router.get("", response_model=PaginatedNotesResponse)
def list_notes(
    params: NoteQueryParams = Depends(),
    service: NoteService = Depends(get_note_service),
) -> PaginatedNotesResponse:
    return service.list_notes(
        limit=params.limit,
        offset=params.offset,
        tag=params.tag,
        search=params.search,
        is_pinned=params.is_pinned,
    )


@router.get("/{note_id}", response_model=NoteResponse)
def get_note(
    note_id: int = Path(..., ge=1),
    service: NoteService = Depends(get_note_service),
) -> NoteResponse:
    return service.get_note(note_id)


@router.put("/{note_id}", response_model=NoteResponse)
def replace_note(
    payload: NoteCreate,
    note_id: int = Path(..., ge=1),
    service: NoteService = Depends(get_note_service),
) -> NoteResponse:
    return service.replace_note(note_id, payload)


@router.patch("/{note_id}", response_model=NoteResponse)
def patch_note(
    payload: NoteUpdate,
    note_id: int = Path(..., ge=1),
    service: NoteService = Depends(get_note_service),
) -> NoteResponse:
    return service.patch_note(note_id, payload)


@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(
    note_id: int = Path(..., ge=1),
    service: NoteService = Depends(get_note_service),
) -> None:
    service.delete_note(note_id)