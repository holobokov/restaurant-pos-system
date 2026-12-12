from abc import ABC, abstractmethod
from typing import Dict, List, Optional

from app.models.order import KitchenTask


class IKitchenTaskRepository(ABC):
    @abstractmethod
    def get_by_zone(self, zone_id: int) -> List[KitchenTask]:
        pass

    @abstractmethod
    def get_all(self) -> List[KitchenTask]:
        pass

    @abstractmethod
    def find_by_id(self, task_id: int) -> Optional[KitchenTask]:
        pass

    @abstractmethod
    def save(self, task: KitchenTask) -> None:
        pass

    @abstractmethod
    def next_id(self) -> int:
        pass


class InMemoryKitchenTaskRepository(IKitchenTaskRepository):
    def __init__(self) -> None:
        self._storage: Dict[int, KitchenTask] = {}
        self._id_seq: int = 1

    def get_by_zone(self, zone_id: int) -> List[KitchenTask]:
        return [task for task in self._storage.values() if task.zone_id == zone_id]

    def get_all(self) -> List[KitchenTask]:
        return list(self._storage.values())

    def find_by_id(self, task_id: int) -> Optional[KitchenTask]:
        return self._storage.get(task_id)

    def save(self, task: KitchenTask) -> None:
        self._storage[task.id] = task

    def next_id(self) -> int:
        current = self._id_seq
        self._id_seq += 1
        return current