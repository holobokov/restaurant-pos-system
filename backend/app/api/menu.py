from fastapi import APIRouter

from app.repositories.menu_repository import InMemoryMenuRepository
from app.schemas.menu import MenuItemDTO
from app.services.menu_service import MenuService

router = APIRouter(prefix="/menu", tags=["menu"])

menu_service = MenuService(InMemoryMenuRepository())


@router.get("", response_model=list[MenuItemDTO])
def get_menu() -> list[MenuItemDTO]:
    """GET /menu: list of available dishes."""
    items = menu_service.get_menu()
    return [MenuItemDTO.model_validate(item) for item in items]
