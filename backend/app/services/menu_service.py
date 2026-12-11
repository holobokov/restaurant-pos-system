from app.models.menu_item import MenuItem
from app.repositories.menu_repository import IMenuRepository


class MenuService:
    """Menu business logic. Talks only to the repository, knows nothing about HTTP."""

    def __init__(self, repo: IMenuRepository) -> None:
        self._repo = repo

    def get_menu(self) -> list[MenuItem]:
        """Return only available dishes (requirement B4)."""
        return [item for item in self._repo.get_published() if item.is_available]
