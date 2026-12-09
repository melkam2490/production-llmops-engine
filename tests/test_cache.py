
from app.cache import SemanticCache


def test_cache_exact_match():
    cache = SemanticCache(threshold=0.95)
    cache.set("What is Python?", "Python is a programming language.")
    assert cache.get("What is Python?") == "Python is a programming language."


def test_cache_dissimilar_question():
    cache = SemanticCache(threshold=0.95)
    cache.set("What is Python?", "Python is a programming language.")
    assert cache.get("How is the weather today?") is None


def test_cache_paraphrase_match():
    cache = SemanticCache(threshold=0.95)
    cache.set("What is Python?", "Python is a programming language.")
    assert cache.get("What is Python") == "Python is a programming language."

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_force_refresh():
    message = "Explain force refresh test 12345"

    first = client.post("/api/chat", json={"message": message})
    assert first.status_code == 200

    second = client.post("/api/chat", json={"message": message})
    assert second.json()["cache_hit"] is True

    third = client.post(
        "/api/chat",
        json={"message": message, "force_refresh": True}
    )
    assert third.status_code == 200
    assert third.json()["cache_hit"] is False
def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
