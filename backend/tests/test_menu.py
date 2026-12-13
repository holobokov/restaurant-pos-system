from decimal import Decimal

from fastapi.testclient import TestClient

from app.main import app
from app.models.menu import MenuItem
from app.repositories.kitchen_task_repository import InMemoryKitchenTaskRepository
from app.repositories.menu_repository import InMemoryMenuRepository
from app.repositories.table_session_repository import InMemoryTableSessionRepository
from app.services.hall_service import HallService

client = TestClient(app)


def make_service(menu_repo: InMemoryMenuRepository) -> HallService:
    """Build a HallService with fresh in-memory repositories."""
    return HallService(
        menu_repo=menu_repo,
        session_repo=InMemoryTableSessionRepository(),
        task_repo=InMemoryKitchenTaskRepository(),
    )


def test_get_menu_returns_items_in_camel_case():
    response = client.get("/menu")

    assert response.status_code == 200
    first = response.json()[0]
    assert "grossPrice" in first
    assert "prepTimeMin" in first
    assert "gross_price" not in first


def test_get_menu_hides_unavailable_dishes():
    response = client.get("/menu")

    assert response.status_code == 200
    names = [item["name"] for item in response.json()]
    assert "Stek Wołowy" not in names
    assert all(item["isAvailable"] for item in response.json())


def test_unavailable_items_are_hidden():
    repo = InMemoryMenuRepository()
    repo._storage[99] = MenuItem(
        id=99,
        name="Niedostępne",
        category="Test",
        gross_price=Decimal("1.00"),
        prep_time_min=1,
        zone_id=1,
        is_available=False,
    )
    service = make_service(repo)

    ids = [item.id for item in service.get_menu()]

    assert 99 not in ids
    assert 1 in ids
