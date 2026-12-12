from datetime import datetime
from decimal import Decimal
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field

from app.models.enums import CourseStatus, TaskStatus


# --- MENU (GET /menu) ---

class MenuItemDTO(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: str
    gross_price: Decimal
    prep_time_min: int
    zone_id: int
    is_available: bool


# --- ZAMÓWIENIA (POST /orders - wejście z frontendu) ---

class OrderItemCreateDTO(BaseModel):
    menu_item_id: int
    quantity: int = Field(default=1, ge=1, description="Liczba porcji (min. 1)")
    guest_number: int = Field(default=1, ge=1)
    notes: str = ""


class OrderCreateDTO(BaseModel):
    table_id: int = Field(..., ge=1)
    course_number: int = Field(default=1, ge=1)
    items: List[OrderItemCreateDTO] = Field(..., min_length=1)


# --- ZAMÓWIENIA (POST /orders - odpowiedź dla frontendu) ---

class KitchenTaskDTO(BaseModel):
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
    model_config = ConfigDict(from_attributes=True)

    id: int
    course_number: int
    serving_time: Optional[datetime] = None
    status: CourseStatus
    tasks: List[KitchenTaskDTO]