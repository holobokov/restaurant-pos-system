from abc import ABC, abstractmethod
from decimal import Decimal
from typing import Dict, List, Optional

from app.models.menu import MenuItem


class IMenuRepository(ABC):
    @abstractmethod
    def find_by_id(self, item_id: int) -> Optional[MenuItem]:
        pass

    @abstractmethod
    def get_published(self) -> List[MenuItem]:
        pass


class InMemoryMenuRepository(IMenuRepository):
    def __init__(self) -> None:
        initial_items = [
            MenuItem(
                id=1,
                name="Burger Klasyczny",
                category="Dania główne",
                gross_price=Decimal("38.00"),
                prep_time_min=15,
                zone_id=1,  # np. Grill
                is_available=True,
            ),
            MenuItem(
                id=2,
                name="Sałatka Cezar",
                category="Przystawki",
                gross_price=Decimal("29.50"),
                prep_time_min=8,
                zone_id=2,  # np. Zimna kuchnia
                is_available=True,
            ),
            MenuItem(
                id=3,
                name="Lemoniada Cytrynowa",
                category="Napoje",
                gross_price=Decimal("14.00"),
                prep_time_min=3,
                zone_id=3,  # np. Bar
                is_available=True,
            ),
            MenuItem(
                id=4,
                name="Stek Wołowy",
                category="Dania główne",
                gross_price=Decimal("75.00"),
                prep_time_min=20,
                zone_id=1,  # np. Grill
                is_available=False,  # celowo niedostępne do testów walidacji
            ),
        ]
        self._storage: Dict[int, MenuItem] = {item.id: item for item in initial_items}

    def find_by_id(self, item_id: int) -> Optional[MenuItem]:
        return self._storage.get(item_id)

    def get_published(self) -> List[MenuItem]:
        return list(self._storage.values())