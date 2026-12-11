from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import menu

app = FastAPI(title="Restaurant POS")

# CORS: allow the frontend (Vite on port 5173) to call this server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers (controllers). New module = new line here.
app.include_router(menu.router)


@app.get("/health")
def health():
    """Check that the server is alive."""
    return {"status": "ok"}
