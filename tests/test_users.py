from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_user():
    response = client.post(
        "/api/v1/users/",
        json={
            "name": "Test User",
            "email": "test@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 200
