from fastapi.testclient import TestClient
from backend import app

client = TestClient(app)

def test_create_note():
    response = client.post("/notes", json={"title": "Test", "content": "pytest works"})
    assert response.status_code == 200
    assert response.json()["title"] == "Test"

def test_get_notes():
    response = client.get("/notes")
    assert response.status_code == 200
    assert type(response.json()) == list