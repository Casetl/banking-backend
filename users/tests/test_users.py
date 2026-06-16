import pytest
from rest_framework.test import APIClient
from users.models import User


@pytest.fixture
def authenticated_client():
    client = APIClient()
    User.objects.create_user(
        email="test@example.com",
        username="testuser",
        password="12345678",
    )
    login = client.post("/api/v1/auth/login/", {
        "email": "test@example.com",
        "password": "12345678",
    })
    client.credentials(HTTP_AUTHORIZATION=f"Bearer {login.data['access']}")
    return client


@pytest.mark.django_db
def test_me_endpoint(authenticated_client):
    response = authenticated_client.get("/api/v1/users/me/")

    assert response.status_code == 200
    assert response.data["email"] == "test@example.com"


@pytest.mark.django_db
def test_get_profile(authenticated_client):
    response = authenticated_client.get("/api/v1/users/me/profile/")

    assert response.status_code == 200
    assert "full_name" in response.data


@pytest.mark.django_db
def test_update_profile(authenticated_client):
    response = authenticated_client.put("/api/v1/users/me/profile/", {
        "full_name": "Juan Perez",
        "phone": "123456789",
        "address": "Test address",
    })

    assert response.status_code == 200
    assert response.data["full_name"] == "Juan Perez"
