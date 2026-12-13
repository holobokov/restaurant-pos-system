"""Pydantic DTO schemas for kitchen HTTP requests and responses."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

from app.models.enums import TaskStatus

# --- Kitchen tasks (GET /tasks and PATCH /tasks/{id}/status - response) ---


class KDSTaskDTO(BaseModel):
    """One portion with its dish, table, course and preparation details."""

    # Keep Python fields in snake_case and expose camelCase names to the frontend.
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        from_attributes=True,
    )

    task_id: int
    item_name: str
    status: TaskStatus
    table_id: int
    course_number: int
    guest_number: int
    notes: str
    frozen_prep_time_min: int
    suggested_start: datetime


# --- Status update (PATCH /tasks/{id}/status - request) ---


class TaskStatusUpdate(BaseModel):
    """Accept only the requested status of a kitchen task."""

    model_config = ConfigDict(extra="forbid")

    status: TaskStatus


# --- Kitchen API errors ---


class KDSErrorDTO(BaseModel):
    """Error message displayed on the kitchen screen."""

    detail: str
