def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}


def test_create_and_get_todo(client):
    response = client.post("/todos", json={"title": "Test task"})

    assert response.status_code == 201
    assert response.get_json()["title"] == "Test task"

    response = client.get("/todos")

    assert response.status_code == 200
    assert len(response.get_json()) == 1
    assert response.get_json()[0]["title"] == "Test task"


def test_create_todo_requires_title(client):
    response = client.post("/todos", json={})

    assert response.status_code == 400
