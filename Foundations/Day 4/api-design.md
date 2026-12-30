# Notes App — REST API Design Spec (v1)

**Base URL:** `http://127.0.0.1:8000/v1`  
**Content-Type:** `application/json`  
**Storage (Day 4):** In-memory (swappable to PostgreSQL + SQLAlchemy on Day 9 via Repository pattern)

---

## 1. Design Principles

- **Versioning:** All endpoints are prefixed with `/v1` to allow breaking changes in future versions (`/v2`) without breaking existing clients.
- **Resource Naming:** Plural nouns (`/notes`), lowercase, no verbs in URLs (use HTTP methods instead).
- **Idempotency:**
  - `GET`, `PUT`, `DELETE` are **idempotent** (repeating the same request produces the same server state).
  - `POST` is **not idempotent** (repeating it creates a new note each time).
- **Validation:** FastAPI + Pydantic automatically return `422 Unprocessable Entity` when path params, query params, or JSON bodies fail validation.

---

## 2. Data Schemas (Pydantic Models)

### `NoteCreate` (request body for `POST`)

```json
{
  "title": "Learn FastAPI",
  "content": "Cover routing, Pydantic, and Depends()",
  "tags": ["backend", "python"],
  "is_pinned": false
}
```

| Field | Type | Required | Constraints / Default |
|---|---|---|---|
| `title` | string | Yes | 1–120 chars |
| `content` | string | Yes | 1–5000 chars |
| `tags` | list[string] | No | default `[]` |
| `is_pinned` | boolean | No | default `false` |

### `NoteUpdate` (request body for `PUT` / `PATCH`)

- **PUT:** Requires all fields (`title`, `content`, `tags`, `is_pinned`) to replace the resource.
- **PATCH:** All fields are optional; only provided fields are updated.

### `NoteResponse` (single note output)

```json
{
  "id": 1,
  "title": "Learn FastAPI",
  "content": "Cover routing, Pydantic, and Depends()",
  "tags": ["backend", "python"],
  "is_pinned": false,
  "created_at": "2026-12-29T10:30:00Z",
  "updated_at": "2026-12-29T10:30:00Z"
}
```

### `PaginatedNotesResponse` (list output)

```json
{
  "total": 24,
  "limit": 10,
  "offset": 0,
  "items": [ ... ]
}
```

---

## 3. Endpoints Overview

| Method | Endpoint | Description | Success Status | Idempotent? |
|---|---|---|---|---|
| `POST` | `/v1/notes` | Create a new note | `201 Created` | No |
| `GET` | `/v1/notes` | List notes (paginated & filtered) | `200 OK` | Yes |
| `GET` | `/v1/notes/{note_id}` | Get a single note by ID | `200 OK` | Yes |
| `PUT` | `/v1/notes/{note_id}` | Replace an entire note | `200 OK` | Yes |
| `PATCH` | `/v1/notes/{note_id}` | Partially update a note | `200 OK` | No* |
| `DELETE` | `/v1/notes/{note_id}` | Delete a note by ID | `204 No Content` | Yes |

\* `PATCH` can be idempotent for simple field assignments, but this is not guaranteed by the HTTP spec.

---

## 4. Endpoint Specifications

### 4.1 Create a Note

`POST /v1/notes`

**Request body:**

```json
{
  "title": "REST API Notes",
  "content": "Status codes: 200, 201, 204, 404, 422",
  "tags": ["backend", "rest"],
  "is_pinned": true
}
```

**Responses:**

- `201 Created` — Returns the created `NoteResponse` object.
- `422 Unprocessable Entity` — Missing required field, empty title, or invalid data type.

### 4.2 List Notes (Pagination & Filtering)

`GET /v1/notes?limit=10&offset=0&tag=backend&search=fastapi`

**Query parameters:**

| Parameter | Type | Default | Constraints | Description |
|---|---|---|---|---|
| `limit` | int | `10` | 1 ≤ limit ≤ 100 | Max number of notes to return |
| `offset` | int | `0` | offset ≥ 0 | Number of notes to skip |
| `tag` | str | `None` | Optional | Filter notes containing this exact tag (case-insensitive) |
| `search` | str | `None` | Optional | Case-insensitive substring match in title or content |
| `is_pinned` | bool | `None` | Optional | Filter by pinned status (`true` / `false`) |

**Responses:**

- `200 OK` — Returns `PaginatedNotesResponse` (`items` is `[]` if no matches; never `404` for an empty list).
- `422 Unprocessable Entity` — Invalid query param (e.g., `limit=-5` or `limit=abc`).

### 4.3 Get a Single Note

`GET /v1/notes/{note_id}`

**Path parameters:** `note_id` (int, required, ≥ 1)

**Responses:**

- `200 OK` — Returns `NoteResponse`.
- `404 Not Found` — Note with `note_id` does not exist:

  ```json
  { "detail": "Note with id 99 not found" }
  ```

- `422 Unprocessable Entity` — `note_id` is not a valid integer (e.g., `/v1/notes/abc`).

### 4.4 Replace a Note (Full Update)

`PUT /v1/notes/{note_id}`

**Request body:** Full `NoteCreate` payload.

**Responses:**

- `200 OK` — Returns the updated `NoteResponse` (with refreshed `updated_at`).
- `404 Not Found` — Note does not exist.
- `422 Unprocessable Entity` — Validation failed on body or `note_id`.

### 4.5 Partially Update a Note

`PATCH /v1/notes/{note_id}`

**Request body (example):**

```json
{
  "is_pinned": true
}
```

**Responses:**

- `200 OK` — Returns the updated `NoteResponse`.
- `404 Not Found` — Note does not exist.
- `422 Unprocessable Entity` — Validation failed.

### 4.6 Delete a Note

`DELETE /v1/notes/{note_id}`

**Responses:**

- `204 No Content` — Note deleted successfully (empty response body).
- `404 Not Found` — Note does not exist.
- `422 Unprocessable Entity` — Invalid `note_id`.

---

## 5. Status Codes Summary

| Code | Meaning | When Used in Notes App |
|---|---|---|
| `200 OK` | Request succeeded | `GET` (list or single), `PUT`, `PATCH` |
| `201 Created` | Resource created | `POST /v1/notes` |
| `204 No Content` | Succeeded, no body | `DELETE /v1/notes/{note_id}` |
| `404 Not Found` | Resource missing | Any `{note_id}` endpoint when ID doesn't exist |
| `422 Unprocessable Entity` | Validation error | Bad JSON body, missing fields, or invalid path/query types |

---

## 6. Planned Folder Structure (Clean Architecture)

```text
Day 4/
├── api-design.md          # This spec
├── requirements.txt       # fastapi, uvicorn
└── app/
    ├── main.py            # FastAPI app instance + /v1 router registration
    ├── schemas.py         # Pydantic models (NoteCreate, NoteUpdate, NoteResponse)
    ├── dependencies.py    # Depends() for pagination/filtering & repository injection
    ├── repository.py      # In-memory storage (swapped for Postgres on Day 9)
    ├── service.py         # Business logic (filtering, timestamps, 404 checks)
    └── routes.py          # /v1/notes endpoints (Controller layer)
```