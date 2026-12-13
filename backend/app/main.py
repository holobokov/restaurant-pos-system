"""Application entry point for the Restaurant POS & KDS FastAPI server."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.hall_router import router as hall_router
from app.api.kds_router import router as kds_router

app = FastAPI(
    title="Restaurant POS & KDS API",
    version="0.1.0",
)

# Allow the Vite frontend dev server to call the API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routers.
app.include_router(hall_router)

app.include_router(kds_router)


@app.get("/health", tags=["System"])
def health_check():
    """Return a simple liveness status for health checks."""
    return {"status": "ok"}
