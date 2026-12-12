"""HTTP endpoints for dining hall / waiter operations (menu browsing and order placement)."""

from typing import List

from fastapi import APIRouter, Depends, HTTPException, status

from app.dependencies import get_hall_service
from app.schemas.hall_schemas import (
    MenuItemDTO,
    OrderCreateDTO,
    OrderResponseDTO,
)
from app.services.hall_service import (
    HallService,
    MenuItemNotFoundError,
    MenuItemUnavailableError,
)

router = APIRouter(tags=["Sala / Kelner"])


@router.get("/menu", response_model=List[MenuItemDTO])
def get_menu(hall_service: HallService = Depends(get_hall_service)):
    """Return the published menu items."""
    return hall_service.get_menu()


@router.post(
    "/orders",
    response_model=OrderResponseDTO,
    status_code=status.HTTP_201_CREATED,
)
def create_order(
    order: OrderCreateDTO,
    hall_service: HallService = Depends(get_hall_service),
):
    """Validate an incoming hall order and create the corresponding kitchen tasks."""
    try:
        return hall_service.confirm_order(order)
    except MenuItemNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc
    except MenuItemUnavailableError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc
