from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

from app.models.enums import CourseStatus
from app.models.order import Course


@dataclass
class Table:
    id: int
    number: int
    is_occupied: bool = False


@dataclass
class TableSession:
    id: int
    table_id: int
    waiter_id: int
    opened_at: datetime = field(default_factory=datetime.now)
    closed_at: Optional[datetime] = None
    is_active: bool = True
    courses: List[Course] = field(default_factory=list)

    def add_course(self, course: Course) -> None:
        self.courses.append(course)

    def can_be_billed(self) -> bool:
        """Rozliczenie jest możliwe, gdy wszystkie tury są wydane lub anulowane."""
        if not self.is_active:
            return False
        allowed_statuses = {
            CourseStatus.SERVED,
            CourseStatus.CANCELLED,
            CourseStatus.COMPLETED_WITH_EXCEPTION,
        }
        return all(course.status in allowed_statuses for course in self.courses)

    def close(self) -> None:
        self.is_active = False
        self.closed_at = datetime.now()