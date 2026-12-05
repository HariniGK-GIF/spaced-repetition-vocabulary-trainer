from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_get_all_words():
    response = client.get("/words/")
    assert response.status_code == 200


def test_get_due_words():
    response = client.get("/words/due/")
    assert response.status_code == 200


def test_get_review_history():
    response = client.get("/words/history/")
    assert response.status_code == 200