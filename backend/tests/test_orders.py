from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_order_accepts_camel_case_and_returns_201():
    payload = {
        "tableId": 3,
        "courseNumber": 1,
        "items": [{"menuItemId": 1, "quantity": 2, "guestNumber": 1, "notes": "bez cebuli"}],
    }

    response = client.post("/orders", json=payload)

    assert response.status_code == 201
    body = response.json()
    assert body["courseNumber"] == 1
    assert "servingTime" in body
    # One kitchen task per portion, with the price frozen at order time.
    assert len(body["tasks"]) == 2
    task = body["tasks"][0]
    assert task["menuItemId"] == 1
    assert task["frozenPrice"] == "38.00"
    assert task["notes"] == "bez cebuli"
    assert task["status"] == "PENDING"


def test_create_order_with_unavailable_dish_returns_400():
    payload = {"tableId": 3, "items": [{"menuItemId": 4}]}

    response = client.post("/orders", json=payload)

    assert response.status_code == 400


def test_create_order_with_unknown_dish_returns_404():
    payload = {"tableId": 3, "items": [{"menuItemId": 999}]}

    response = client.post("/orders", json=payload)

    assert response.status_code == 404
