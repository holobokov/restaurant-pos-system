"""Dependency injection providers for shared repositories and services."""

from app.repositories.kitchen_task_repository import InMemoryKitchenTaskRepository
from app.repositories.menu_repository import InMemoryMenuRepository
from app.repositories.table_session_repository import InMemoryTableSessionRepository
from app.services.hall_service import HallService

# Shared in-memory singleton instances for Prototype #1 (data resets on restart).
_menu_repo = InMemoryMenuRepository()
_session_repo = InMemoryTableSessionRepository()
_task_repo = InMemoryKitchenTaskRepository()

_hall_service = HallService(
    menu_repo=_menu_repo,
    session_repo=_session_repo,
    task_repo=_task_repo,
)


def get_menu_repository() -> InMemoryMenuRepository:
    """Provide the shared menu repository instance."""
    return _menu_repo


def get_session_repository() -> InMemoryTableSessionRepository:
    """Provide the shared table session repository instance."""
    return _session_repo


def get_task_repository() -> InMemoryKitchenTaskRepository:
    """Provide the shared kitchen task repository instance."""
    return _task_repo


def get_hall_service() -> HallService:
    """Provide the shared hall service instance."""
    return _hall_service
