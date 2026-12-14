"""Domain models for restaurant tables and active dining sessions."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import List, Optional

from app.models.enums import CourseStatus
from app.models.order import Course


@dataclass
class Table:
    """Physical restaurant table tracked on the hall layout."""

    id: int
    number: int
    is_occupied: bool = False


@dataclass
class TableSession:
    """Active or closed dining session grouping all courses ordered at a table."""

    id: int
    table_id: int
    waiter_id: int
    opened_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    closed_at: Optional[datetime] = None
    is_active: bool = True
    courses: List[Course] = field(default_factory=list)

    def add_course(self, course: Course) -> None:
        """Attach a new serving course to this session."""
        self.courses.append(course)

    def can_be_billed(self) -> bool:
        """Return True if the session is active and all courses are served or cancelled."""
        if not self.is_active:
            return False
        allowed_statuses = {
            CourseStatus.SERVED,
            CourseStatus.CANCELLED,
            CourseStatus.COMPLETED_WITH_EXCEPTION,
        }
        return all(course.status in allowed_statuses for course in self.courses)

    def close(self) -> None:
        """Mark the session as closed and record the closing timestamp."""
        self.is_active = False
        self.closed_at = datetime.now(timezone.utc)
