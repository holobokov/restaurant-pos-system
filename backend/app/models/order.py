"""Domain models for kitchen tasks and serving courses."""

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from typing import List, Optional

from app.models.enums import CourseStatus, TaskStatus


@dataclass
class KitchenTask:
    """Single portion preparation unit routed to a kitchen zone (KDS)."""

    id: int
    menu_item_id: int
    zone_id: int
    frozen_price: Decimal
    frozen_prep_time_min: int
    guest_number: int = 1
    notes: str = ""
    status: TaskStatus = TaskStatus.PENDING
    suggested_start: Optional[datetime] = None

    def __post_init__(self) -> None:
        if self.frozen_price <= Decimal("0.00"):
            raise ValueError("Utrwalona cena musi być większa od 0 PLN.")
        if self.frozen_prep_time_min < 0:
            raise ValueError("Utrwalony czas przygotowania nie może być ujemny.")
        if self.guest_number < 1:
            raise ValueError("Numer gościa musi być liczbą dodatnią.")

    def update_status(self, new_status: TaskStatus) -> None:
        """Transition the task to a new lifecycle status."""
        self.status = new_status


@dataclass
class Course:
    """Group of kitchen tasks meant to be served together as one course."""

    id: int
    course_number: int
    serving_time: Optional[datetime] = None
    status: CourseStatus = CourseStatus.PLANNED
    tasks: List[KitchenTask] = field(default_factory=list)

    def add_task(self, task: KitchenTask) -> None:
        """Append a kitchen task to this course."""
        self.tasks.append(task)

    def calculate_earliest_time(self, now: Optional[datetime] = None) -> datetime:
        """Return the earliest possible serving time (now + longest active prep time)."""
        reference_time = now or datetime.now(timezone.utc)
        active_tasks = [t for t in self.tasks if t.status != TaskStatus.CANCELLED]
        if not active_tasks:
            return reference_time

        max_prep_min = max(t.frozen_prep_time_min for t in active_tasks)
        return reference_time + timedelta(minutes=max_prep_min)

    def update_serving_time(self, new_serving_time: datetime) -> None:
        """Update the target serving time and recalculate suggested starts for PENDING tasks."""
        self.serving_time = new_serving_time
        for task in self.tasks:
            if task.status == TaskStatus.PENDING:
                task.suggested_start = new_serving_time - timedelta(
                    minutes=task.frozen_prep_time_min
                )
