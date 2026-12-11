from decimal import Decimal

from fastapi.testclient import TestClient

from app.main import app
from app.models.menu_item import MenuItem
from app.repositories.menu_repository import InMemoryMenuRepository
from app.services.menu_service import MenuService

client = TestClient(app)


def test_get_menu_returns_items_in_camel_case():
    response = client.get("/menu")

    assert response.status_code == 200
    first = response.json()[0]
    assert "grossPrice" in first
    assert "prepTimeMin" in first


def test_unavailable_items_are_hidden():
    repo = InMemoryMenuRepository()
    repo._storage[99] = MenuItem(99, "Niedostępne", "Test", Decimal("1.00"), 1, is_available=False)
    service = MenuService(repo)

    ids = [item.id for item in service.get_menu()]

    assert 99 not in ids
