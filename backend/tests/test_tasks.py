from collections.abc import Iterator
from datetime import datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from app.dependencies import get_hall_service, get_kds_service
from app.main import app
from app.models.enums import CourseStatus, TaskStatus
from app.repositories.kitchen_task_repository import InMemoryKitchenTaskRepository
from app.repositories.menu_repository import InMemoryMenuRepository
from app.repositories.table_session_repository import InMemoryTableSessionRepository
from app.services.hall_service import HallService
from app.services.kds_service import KDSService

Api = tuple[TestClient, InMemoryKitchenTaskRepository]


@pytest.fixture
def sessions() -> InMemoryTableSessionRepository:
    return InMemoryTableSessionRepository()


@pytest.fixture
def api(monkeypatch: pytest.MonkeyPatch, sessions: InMemoryTableSessionRepository) -> Iterator[Api]:
    # Fresh storage for every case, shared by both services.
    menu = InMemoryMenuRepository()
    tasks = InMemoryKitchenTaskRepository()
    hall = HallService(menu, sessions, tasks)
    kitchen = KDSService(tasks, menu, sessions)
    monkeypatch.setitem(app.dependency_overrides, get_hall_service, lambda: hall)
    monkeypatch.setitem(app.dependency_overrides, get_kds_service, lambda: kitchen)
    with TestClient(app) as client:
        yield client, tasks


def test_queue_from_order(api: Api) -> None:
    client, tasks = api
    assert client.get("/tasks").json() == []

    # The current hall endpoint still accepts snake_case.
    order = {
        "table_id": 3,
        "course_number": 2,
        "items": [
            {"menu_item_id": 2},
            {"menu_item_id": 1, "quantity": 2, "guest_number": 4, "notes": "bez cebuli"},
        ],
    }
    assert client.post("/orders", json=order).status_code == 201
    salad, first, second = tasks.get_all()
    response = client.get("/tasks")
    assert response.status_code == 200
    rows = response.json()
    assert [row["taskId"] for row in rows] == [first.id, second.id, salad.id]
    assert first.suggested_start is not None
    start = first.suggested_start
    assert datetime.fromisoformat(rows[2]["suggestedStart"]) - start == timedelta(minutes=7)
    assert rows[0] == {
        "taskId": first.id,
        "itemName": "Burger Klasyczny",
        "status": "PENDING",
        "tableId": 3,
        "courseNumber": 2,
        "guestNumber": 4,
        "notes": "bez cebuli",
        "frozenPrepTimeMin": 15,
        "suggestedStart": start.isoformat().replace("+00:00", "Z"),
    }


@pytest.mark.parametrize("before", list(TaskStatus))
@pytest.mark.parametrize("after", list(TaskStatus))
def test_transitions(api: Api, before: TaskStatus, after: TaskStatus) -> None:
    client, tasks = api
    order = {"table_id": 3, "items": [{"menu_item_id": 1}]}
    assert client.post("/orders", json=order).status_code == 201
    task = tasks.get_all()[0]
    task.update_status(before)

    response = client.patch(f"/tasks/{task.id}/status", json={"status": after.value})
    rows = client.get("/tasks").json()
    allowed = {
        ("PENDING", "IN_PROGRESS"),
        ("IN_PROGRESS", "READY"),
        ("READY", "IN_PROGRESS"),
    }
    if (before.value, after.value) in allowed:
        assert response.status_code == 200
        assert response.json()["status"] == after.value
        assert rows == [response.json()]
        assert task.status == after
    else:
        assert response.status_code == 409
        assert before.value in response.json()["detail"]
        assert task.status == before
        if before in {TaskStatus.SERVED, TaskStatus.CANCELLED}:
            assert rows == []
        else:
            assert rows[0]["status"] == before.value


@pytest.mark.parametrize(
    ("course_status", "expected_code"),
    [
        (CourseStatus.IN_PROGRESS, 200),
        (CourseStatus.READY_TO_SERVE, 200),
        (CourseStatus.SERVING, 409),
        (CourseStatus.SERVED, 409),
        (CourseStatus.COMPLETED_WITH_EXCEPTION, 409),
        (CourseStatus.CANCELLED, 409),
        (CourseStatus.PLANNED, 409),
    ],
)
def test_undo_ready(
    api: Api,
    sessions: InMemoryTableSessionRepository,
    course_status: CourseStatus,
    expected_code: int,
) -> None:
    client, tasks = api
    order = {"table_id": 3, "items": [{"menu_item_id": 1}]}
    assert client.post("/orders", json=order).status_code == 201
    task = tasks.get_all()[0]
    url = f"/tasks/{task.id}/status"
    for status in ("IN_PROGRESS", "READY"):
        assert client.patch(url, json={"status": status}).status_code == 200

    # Simulate the course state until the waiter API supports serving.
    _, course = sessions.get_task_contexts()[task.id]
    course.status = course_status
    response = client.patch(url, json={"status": "IN_PROGRESS"})

    assert response.status_code == expected_code
    if expected_code == 200:
        assert response.json()["status"] == "IN_PROGRESS"
        assert task.status == TaskStatus.IN_PROGRESS
        assert course.status == CourseStatus.IN_PROGRESS
        assert client.patch(url, json={"status": "READY"}).status_code == 200
    else:
        assert response.json()["detail"]
        assert task.status == TaskStatus.READY
        assert course.status == course_status


def test_missing_task(api: Api) -> None:
    client, _ = api
    response = client.patch("/tasks/99/status", json={"status": "IN_PROGRESS"})
    assert response.status_code == 404
    assert "99" in response.json()["detail"]


@pytest.mark.parametrize("body", [{"status": "DONE"}, {"status": "READY", "tableId": 9}])
def test_invalid_body(api: Api, body: dict[str, object]) -> None:
    client, _ = api
    response = client.patch("/tasks/1/status", json=body)
    assert response.status_code == 422
    assert isinstance(response.json()["detail"], str)
