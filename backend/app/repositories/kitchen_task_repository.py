"""Repository interface and in-memory implementation for kitchen tasks."""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional

from app.models.order import KitchenTask


class IKitchenTaskRepository(ABC):
    """Abstract storage contract for persisting and querying kitchen tasks."""

    @abstractmethod
    def get_by_zone(self, zone_id: int) -> List[KitchenTask]:
        """Return all kitchen tasks assigned to the given preparation zone."""
        pass

    @abstractmethod
    def get_all(self) -> List[KitchenTask]:
        """Return all stored kitchen tasks."""
        pass

    @abstractmethod
    def find_by_id(self, task_id: int) -> Optional[KitchenTask]:
        """Return a kitchen task by its ID, or None if not found."""
        pass

    @abstractmethod
    def save(self, task: KitchenTask) -> None:
        """Create or update a kitchen task in storage."""
        pass

    @abstractmethod
    def next_id(self) -> int:
        """Generate the next unique kitchen task ID."""
        pass


class InMemoryKitchenTaskRepository(IKitchenTaskRepository):
    """In-memory kitchen task repository for Prototype #1 (lost on server restart)."""

    def __init__(self) -> None:
        self._storage: Dict[int, KitchenTask] = {}
        self._id_seq: int = 1

    def get_by_zone(self, zone_id: int) -> List[KitchenTask]:
        """Return all tasks routed to the specified zone."""
        return [task for task in self._storage.values() if task.zone_id == zone_id]

    def get_all(self) -> List[KitchenTask]:
        """Return every task currently stored in memory."""
        return list(self._storage.values())

    def find_by_id(self, task_id: int) -> Optional[KitchenTask]:
        """Look up a task by ID in the in-memory dictionary."""
        return self._storage.get(task_id)

    def save(self, task: KitchenTask) -> None:
        """Store or overwrite the given task keyed by its ID."""
        self._storage[task.id] = task

    def next_id(self) -> int:
        """Return the next auto-incremented task ID."""
        current = self._id_seq
        self._id_seq += 1
        return current
