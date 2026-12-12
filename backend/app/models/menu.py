from dataclasses import dataclass
from decimal import Decimal


@dataclass
class PreparationZone:
    id: int
    name: str
    is_active: bool = True

    def __post_init__(self) -> None:
        if not self.name or not self.name.strip():
            raise ValueError("Nazwa strefy przygotowania nie może być pusta.")


@dataclass
class MenuItem:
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
        self.is_available = is_available