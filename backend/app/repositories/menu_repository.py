"""Repository interface and in-memory seed implementation for menu items."""

from abc import ABC, abstractmethod
from decimal import Decimal
from typing import Dict, List, Optional

from app.models.menu import MenuItem


class IMenuRepository(ABC):
    """Abstract storage contract for reading restaurant menu items."""

    @abstractmethod
    def find_by_id(self, item_id: int) -> Optional[MenuItem]:
        """Return a menu item by its ID, or None if not found."""
        pass

    @abstractmethod
    def get_published(self) -> List[MenuItem]:
        """Return all published menu items."""
        pass


class InMemoryMenuRepository(IMenuRepository):
    """In-memory menu repository pre-populated with sample dishes for Prototype #1."""

    def __init__(self) -> None:
        initial_items = [
            MenuItem(
                id=1,
                name="Burger Klasyczny",
                category="Dania główne",
                gross_price=Decimal("38.00"),
                prep_time_min=15,
                zone_id=1,  # e.g., Grill
                is_available=True,
            ),
            MenuItem(
                id=2,
                name="Sałatka Cezar",
                category="Przystawki",
                gross_price=Decimal("29.50"),
                prep_time_min=8,
                zone_id=2,  # e.g., Cold kitchen
                is_available=True,
            ),
            MenuItem(
                id=3,
                name="Lemoniada Cytrynowa",
                category="Napoje",
                gross_price=Decimal("14.00"),
                prep_time_min=3,
                zone_id=3,  # e.g., Bar
                is_available=True,
            ),
            MenuItem(
                id=4,
                name="Stek Wołowy",
                category="Dania główne",
                gross_price=Decimal("75.00"),
                prep_time_min=20,
                zone_id=1,  # e.g., Grill
                is_available=False,  # Intentionally unavailable for validation testing
            ),
        ]
        self._storage: Dict[int, MenuItem] = {item.id: item for item in initial_items}

    def find_by_id(self, item_id: int) -> Optional[MenuItem]:
        """Look up a menu item by ID in the in-memory dictionary."""
        return self._storage.get(item_id)

    def get_published(self) -> List[MenuItem]:
        """Return all menu items currently stored in memory."""
        return list(self._storage.values())
