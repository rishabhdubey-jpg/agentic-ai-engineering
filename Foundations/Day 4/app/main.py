from fastapi import FastAPI
from app.routes import router as notes_router

app = FastAPI(
    title="Notes App API",
    version="1.0.0",
    description="Day 4 — REST API Design + FastAPI with in-memory storage",
)

app.include_router(notes_router)


@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}