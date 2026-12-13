from threading import Lock

from app.models.enums import CourseStatus, TaskStatus
from app.models.order import Course, KitchenTask
from app.repositories.kitchen_task_repository import IKitchenTaskRepository
from app.repositories.menu_repository import IMenuRepository
from app.repositories.table_session_repository import ITableSessionRepository
from app.schemas.kds_schemas import KDSTaskDTO

VISIBLE = {TaskStatus.PENDING, TaskStatus.IN_PROGRESS, TaskStatus.READY}
NEXT_STATUS = {
    TaskStatus.PENDING: TaskStatus.IN_PROGRESS,
    TaskStatus.IN_PROGRESS: TaskStatus.READY,
    TaskStatus.READY: TaskStatus.IN_PROGRESS,  # D4: undo before serving
}


class TaskNotFoundError(Exception):
    pass


class TaskConflictError(Exception):
    pass


class TaskDataError(Exception):
    pass


class KDSService:
    def __init__(
        self,
        task_repo: IKitchenTaskRepository,
        menu_repo: IMenuRepository,
        session_repo: ITableSessionRepository,
    ) -> None:
        self._tasks = task_repo
        self._menu = menu_repo
        self._sessions = session_repo
        self._lock = Lock()

    def _to_dto(self, task: KitchenTask, table_id: int, course: Course) -> KDSTaskDTO:
        item = self._menu.find_by_id(task.menu_item_id)
        if item is None or task.suggested_start is None:
            raise TaskDataError(f"Brakuje nazwy dania lub czasu startu zadania {task.id}.")

        return KDSTaskDTO(
            task_id=task.id,
            item_name=item.name,
            status=task.status,
            table_id=table_id,
            course_number=course.course_number,
            guest_number=task.guest_number,
            notes=task.notes,
            frozen_prep_time_min=task.frozen_prep_time_min,
            suggested_start=task.suggested_start,
        )

    def get_queue(self) -> list[KDSTaskDTO]:
        with self._lock:
            # Orders save tasks before attaching the course to a session.
            contexts = self._sessions.get_task_contexts()
            queue = []
            for task in self._tasks.get_all():
                if task.status in VISIBLE and task.id in contexts:
                    table_id, course = contexts[task.id]
                    queue.append(self._to_dto(task, table_id, course))

        return sorted(queue, key=lambda row: (row.suggested_start, row.task_id))

    def update_task_status(self, task_id: int, new_status: TaskStatus) -> KDSTaskDTO:
        # Keep the check and write together for concurrent kitchen requests.
        with self._lock:
            task = self._tasks.find_by_id(task_id)
            if task is None:
                raise TaskNotFoundError(f"Nie znaleziono zadania {task_id}.")

            allowed = NEXT_STATUS.get(task.status)
            if allowed is None:
                raise TaskConflictError(f"Nie można zmienić statusu {task.status.value} w kuchni.")
            if new_status != allowed:
                raise TaskConflictError(
                    f"Zadanie {task_id} ma status {task.status.value}. "
                    f"Możesz ustawić tylko {allowed.value}."
                )

            context = self._sessions.get_task_contexts().get(task_id)
            if context is None:
                raise TaskConflictError("Zadanie nie należy do aktywnej sesji stolika.")

            table_id, course = context
            if course.status == CourseStatus.SERVING:
                raise TaskConflictError("Kelner rozpoczął wydawanie tury. Zmiany są zablokowane.")

            # Only undoing READY can reopen a course that is ready to serve.
            reopen_course = (
                task.status == TaskStatus.READY and course.status == CourseStatus.READY_TO_SERVE
            )
            if course.status != CourseStatus.IN_PROGRESS and not reopen_course:
                raise TaskConflictError("Stan tury nie pozwala na zmianę statusu zadania.")

            # Validate the response before changing either shared object.
            result = self._to_dto(task, table_id, course)
            task.update_status(new_status)
            if reopen_course:
                course.status = CourseStatus.IN_PROGRESS
            self._tasks.save(task)
            result.status = task.status
            return result
