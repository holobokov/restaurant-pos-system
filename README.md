# restaurant-pos-system

Restaurant POS & KDS system (FastAPI + React/Vite).

## Running with Docker Compose (recommended)

### Prerequisites
- [Docker](https://docs.docker.com/get-docker/) with the **Docker Compose** plugin (included in Docker Desktop)

### Start the application
From the repository root directory, run:

```bash
docker compose up -d --build
```

This builds both images (`backend` and `frontend`) and starts the containers in the background.

### Available URLs
- **Frontend (web app):** http://localhost:5173
- **Backend – API docs (Swagger UI):** http://localhost:8000/docs
- **Backend – health check:** http://localhost:8000/health

### Useful commands
- Follow logs from both services:
  ```bash
  docker compose logs -f
  ```
- Stop and remove the containers:
  ```bash
  docker compose down
  ```

> **Note (Prototype #1):** Backend data is stored in memory and resets whenever the container restarts.

## Running locally (without Docker)

Detailed instructions for running each module separately are in:
- [backend/README.md](backend/README.md)
- [frontend/README.md](frontend/README.md)


