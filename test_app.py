"""Pruebas para la aplicación de control de tareas."""

import pytest

import app as app_module


@pytest.fixture(autouse=True)
def _reset_state():
    """Reinicia el estado global antes de cada prueba."""
    app_module.tasks.clear()
    app_module._next_id = 1


@pytest.fixture()
def client():
    app_module.app.config["TESTING"] = True
    with app_module.app.test_client() as c:
        yield c


def test_index_empty(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert "No hay tareas" in resp.data.decode()


def test_add_task(client):
    resp = client.post("/tasks", data={"title": "Mi tarea"}, follow_redirects=True)
    assert resp.status_code == 200
    assert "Mi tarea" in resp.data.decode()


def test_add_empty_title(client):
    resp = client.post("/tasks", data={"title": "  "})
    assert resp.status_code == 302
    assert len(app_module.tasks) == 0


def test_toggle_task(client):
    client.post("/tasks", data={"title": "Tarea 1"}, follow_redirects=True)
    assert app_module.tasks[0]["done"] is False
    client.post("/tasks/1/toggle", follow_redirects=True)
    assert app_module.tasks[0]["done"] is True


def test_delete_task(client):
    client.post("/tasks", data={"title": "Borrar"}, follow_redirects=True)
    assert len(app_module.tasks) == 1
    client.post("/tasks/1/delete", follow_redirects=True)
    assert len(app_module.tasks) == 0


def test_get_tasks_json(client):
    client.post("/tasks", data={"title": "JSON task"}, follow_redirects=True)
    resp = client.get("/tasks")
    data = resp.get_json()
    assert len(data) == 1
    assert data[0]["title"] == "JSON task"
