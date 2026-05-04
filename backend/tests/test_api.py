import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_get_topics():
    """Test topics endpoint"""
    response = client.get("/api/v1/topics")
    assert response.status_code == 200
    assert "topics" in response.json()
    assert len(response.json()["topics"]) > 0


def test_create_session_missing_data():
    """Test session creation with missing data"""
    response = client.post("/api/v1/sessions", json={})
    assert response.status_code == 422  # Validation error


def test_get_nonexistent_session():
    """Test getting a non-existent session"""
    response = client.get("/api/v1/sessions/nonexistent-id")
    assert response.status_code == 404


# Note: Full integration tests require IBM services to be configured
# These are basic API structure tests

# Made with Bob
