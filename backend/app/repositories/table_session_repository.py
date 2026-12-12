from abc import ABC, abstractmethod
from typing import Dict, Optional

from app.models.table import TableSession


class ITableSessionRepository(ABC):
    @abstractmethod
    def find_active_by_table_id(self, table_id: int) -> Optional[TableSession]:
        pass

    @abstractmethod
    def save(self, session: TableSession) -> None:
        pass

    @abstractmethod
    def next_session_id(self) -> int:
        pass

    @abstractmethod
    def next_course_id(self) -> int:
        pass


class InMemoryTableSessionRepository(ITableSessionRepository):
    def __init__(self) -> None:
        self._storage: Dict[int, TableSession] = {}
        self._session_id_seq: int = 1
        self._course_id_seq: int = 1

    def find_active_by_table_id(self, table_id: int) -> Optional[TableSession]:
        for session in self._storage.values():
            if session.table_id == table_id and session.is_active:
                return session
        return None

    def save(self, session: TableSession) -> None:
        self._storage[session.id] = session

    def next_session_id(self) -> int:
        current = self._session_id_seq
        self._session_id_seq += 1
        return current

    def next_course_id(self) -> int:
        current = self._course_id_seq
        self._course_id_seq += 1
        return current