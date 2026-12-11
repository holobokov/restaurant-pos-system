from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Restaurant POS")

# CORS: дозволяємо фронтенду (Vite на порту 5173) звертатися до сервера
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    """Перевірка, що сервер живий."""
    return {"status": "ok"}
