"""Repository interface and in-memory implementation for table sessions."""

from abc import ABC, abstractmethod
from typing import Dict, Optional

from app.models.order import Course
from app.models.table import TableSession


class ITableSessionRepository(ABC):
    """Abstract storage contract for managing dining table sessions and course IDs."""

    @abstractmethod
    def find_active_by_table_id(self, table_id: int) -> Optional[TableSession]:
        """Return the currently active session for the given table, or None."""
        pass

    @abstractmethod
    def get_task_contexts(self) -> dict[int, tuple[int, Course]]:
        """Map task IDs to table IDs and courses in active sessions."""
        pass

    @abstractmethod
    def save(self, session: TableSession) -> None:
        """Create or update a table session in storage."""
        pass

    @abstractmethod
    def next_session_id(self) -> int:
        """Generate the next unique table session ID."""
        pass

    @abstractmethod
    def next_course_id(self) -> int:
        """Generate the next unique course ID."""
        pass


class InMemoryTableSessionRepository(ITableSessionRepository):
    """In-memory table session repository for Prototype #1 (lost on server restart)."""

    def __init__(self) -> None:
        self._storage: Dict[int, TableSession] = {}
        self._session_id_seq: int = 1
        self._course_id_seq: int = 1

    def find_active_by_table_id(self, table_id: int) -> Optional[TableSession]:
        """Scan stored sessions to find an active one matching the given table ID."""
        for session in self._storage.values():
            if session.table_id == table_id and session.is_active:
                return session
        return None

    def get_task_contexts(self) -> dict[int, tuple[int, Course]]:
        # Read all active sessions once per queue refresh
        contexts = {}
        for session in list(self._storage.values()):
            if session.is_active:
                for course in session.courses:
                    for task in course.tasks:
                        contexts[task.id] = (session.table_id, course)
        return contexts

    def save(self, session: TableSession) -> None:
        """Store or overwrite the given session keyed by its ID."""
        self._storage[session.id] = session

    def next_session_id(self) -> int:
        """Return the next auto-incremented session ID."""
        current = self._session_id_seq
        self._session_id_seq += 1
        return current

    def next_course_id(self) -> int:
        """Return the next auto-incremented course ID."""
        current = self._course_id_seq
        self._course_id_seq += 1
        return current
