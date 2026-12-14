"""Domain models for kitchen preparation zones and menu items."""

from dataclasses import dataclass
from decimal import Decimal


@dataclass
class PreparationZone:
    """Kitchen or bar station responsible for preparing specific menu items."""

    id: int
    name: str
    is_active: bool = True

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Nazwa strefy przygotowania nie może być pusta.")


@dataclass
class MenuItem:
    """Dish or drink offered on the restaurant menu."""

    id: int
    name: str
    category: str
    gross_price: Decimal
    prep_time_min: int
    zone_id: int
    is_available: bool = True

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Nazwa pozycji menu nie może być pusta.")
        if self.gross_price <= Decimal("0.00"):
            raise ValueError("Cena brutto musi być większa od 0 PLN.")
        if self.prep_time_min < 0:
            raise ValueError("Czas przygotowania nie może być ujemny.")

    def set_availability(self, is_available: bool) -> None:
        """Toggle whether the menu item can currently be ordered."""
        self.is_available = is_available
