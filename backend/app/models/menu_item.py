from dataclasses import dataclass
from decimal import Decimal


@dataclass
class MenuItem:
    """Menu item (MenuItem class from the UML diagram)."""

    id: int
    name: str
    category: str
    gross_price: Decimal
    prep_time_min: int
    is_available: bool = True
