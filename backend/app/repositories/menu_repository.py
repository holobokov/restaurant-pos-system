from abc import ABC, abstractmethod
from decimal import Decimal

from app.models.menu_item import MenuItem


class IMenuRepository(ABC):
    """Interface: the methods every menu storage must provide.

    For now there is only the in-memory version. Later we will add
    SqlMenuRepository with the same methods, and the rest of the code
    will not need to change.
    """

    @abstractmethod
    def get_published(self) -> list[MenuItem]: ...

    @abstractmethod
    def find_by_id(self, item_id: int) -> MenuItem | None: ...


class InMemoryMenuRepository(IMenuRepository):
    """In-memory storage (Prototype #1). Data is lost on restart."""

    def __init__(self) -> None:
        self._storage: dict[int, MenuItem] = {
            1: MenuItem(1, "Pizza Margherita", "Dania główne", Decimal("32.00"), 15),
            2: MenuItem(2, "Zupa pomidorowa", "Zupy", Decimal("14.50"), 5),
            3: MenuItem(3, "Lemoniada", "Napoje", Decimal("9.00"), 2),
        }

    def get_published(self) -> list[MenuItem]:
        return list(self._storage.values())

    def find_by_id(self, item_id: int) -> MenuItem | None:
        return self._storage.get(item_id)
