from typing import List, Tuple

from app.models.enums import CourseStatus, TaskStatus
from app.models.menu import MenuItem
from app.models.order import Course, KitchenTask
from app.models.table import TableSession
from app.repositories.kitchen_task_repository import IKitchenTaskRepository
from app.repositories.menu_repository import IMenuRepository
from app.repositories.table_session_repository import ITableSessionRepository
from app.schemas.hall_schemas import OrderCreateDTO, OrderItemCreateDTO


# --- Wyjątki domenowe (niezależne od HTTP / FastAPI) ---

class MenuItemNotFoundError(Exception):
    pass


class MenuItemUnavailableError(Exception):
    pass


# --- Serwis logiki biznesowej ---

class HallService:
    def __init__(
        self,
        menu_repo: IMenuRepository,
        session_repo: ITableSessionRepository,
        task_repo: IKitchenTaskRepository,
    ) -> None:
        self._menu_repo = menu_repo
        self._session_repo = session_repo
        self._task_repo = task_repo

    def get_menu(self) -> List[MenuItem]:
        """Zwraca opublikowaną kartę menu."""
        return self._menu_repo.get_published()

    def confirm_order(self, order_dto: OrderCreateDTO, waiter_id: int = 1) -> Course:
        """
        Waliduje pozycje menu, tworzy turę (Course) oraz zadania kuchenne (KitchenTask),
        utrwala ceny i czasy przygotowania, a następnie zapisuje wszystko w repozytoriach.
        """
        # 1. Walidacja wszystkich pozycji PRZED jakimkolwiek zapisem (wszystko albo nic)
        validated_pairs: List[Tuple[OrderItemCreateDTO, MenuItem]] = []
        for item_in in order_dto.items:
            menu_item = self._menu_repo.find_by_id(item_in.menu_item_id)
            if menu_item is None:
                raise MenuItemNotFoundError(
                    f"Pozycja menu o ID {item_in.menu_item_id} nie istnieje."
                )
            if not menu_item.is_available:
                raise MenuItemUnavailableError(
                    f"Danie '{menu_item.name}' (ID {menu_item.id}) jest obecnie niedostępne."
                )
            validated_pairs.append((item_in, menu_item))

        # 2. Pobranie aktywnej sesji stolika lub automatyczne otwarcie nowej (wygodne w Prototypie #1)
        session = self._session_repo.find_active_by_table_id(order_dto.table_id)
        if session is None:
            session = TableSession(
                id=self._session_repo.next_session_id(),
                table_id=order_dto.table_id,
                waiter_id=waiter_id,
            )

        # 3. Utworzenie tury podania (Course)
        course = Course(
            id=self._session_repo.next_course_id(),
            course_number=order_dto.course_number,
            status=CourseStatus.IN_PROGRESS,
        )

        # 4. Rozbicie pozycji na pojedyncze zadania kuchenne (1 porcja = 1 KitchenTask)
        for item_in, menu_item in validated_pairs:
            for _ in range(item_in.quantity):
                task = KitchenTask(
                    id=self._task_repo.next_id(),
                    menu_item_id=menu_item.id,
                    zone_id=menu_item.zone_id,
                    frozen_price=menu_item.gross_price,
                    frozen_prep_time_min=menu_item.prep_time_min,
                    guest_number=item_in.guest_number,
                    notes=item_in.notes,
                    status=TaskStatus.PENDING,
                )
                course.add_task(task)

        # 5. Wyliczenie najwcześniejszego czasu podania i sugerowanego startu dla każdej strefy
        earliest_serving_time = course.calculate_earliest_time()
        course.update_serving_time(earliest_serving_time)

        # 6. Zapis zadań do repozytorium KDS oraz aktualizacja sesji stolika
        for task in course.tasks:
            self._task_repo.save(task)

        session.add_course(course)
        self._session_repo.save(session)

        return course