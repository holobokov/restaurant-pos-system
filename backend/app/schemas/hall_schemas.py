"""Pydantic DTO schemas for dining hall HTTP requests and responses."""

from datetime import datetime
from decimal import Decimal
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import CourseStatus, TaskStatus

# --- Menu (GET /menu) ---


class MenuItemDTO(BaseModel):
    """Serialized representation of a menu item returned to clients."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    gross_price: Decimal
    prep_time_min: int
    zone_id: int
    is_available: bool


# --- Orders (POST /orders - incoming request payload) ---


class OrderItemCreateDTO(BaseModel):
    """Single dish entry inside a new order request."""

    menu_item_id: int
    quantity: int = Field(default=1, ge=1, description="Liczba porcji (min. 1)")
    guest_number: int = Field(default=1, ge=1)
    notes: str = ""


class OrderCreateDTO(BaseModel):
    """Request payload for creating a new course order from the dining hall."""

    table_id: int = Field(..., ge=1)
    course_number: int = Field(default=1, ge=1)
    items: List[OrderItemCreateDTO] = Field(..., min_length=1)


# --- Orders (POST /orders - outgoing response payload) ---


class KitchenTaskDTO(BaseModel):
    """Serialized representation of a single kitchen task generated for a course."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    menu_item_id: int
    zone_id: int
    frozen_price: Decimal
    frozen_prep_time_min: int
    guest_number: int
    notes: str
    status: TaskStatus
    suggested_start: Optional[datetime] = None


class OrderResponseDTO(BaseModel):
    """Response payload representing the created course and its kitchen tasks."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    course_number: int
    serving_time: Optional[datetime] = None
    status: CourseStatus
    tasks: List[KitchenTaskDTO]
