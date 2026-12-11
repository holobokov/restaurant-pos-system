from decimal import Decimal

from app.schemas.base import CamelModel


class MenuItemDTO(CamelModel):
    """How a single dish looks in JSON sent to the frontend."""

    id: int
    name: str
    category: str
    gross_price: Decimal
    prep_time_min: int
