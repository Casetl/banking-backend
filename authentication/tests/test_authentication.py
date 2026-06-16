import pytest
from rest_framework.test import APIClient
from users.models import User


@pytest.mark.django_db
def test_user_registration():
    client = APIClient()

    response = client.post("/api/v1/auth/register/", {
        "email": "test@example.com",
        "username": "testuser",
        "password": "12345678",
    })

    assert response.status_code == 201
    assert User.objects.filter(email="test@example.com").exists()


@pytest.mark.django_db
def test_user_login():
    client = APIClient()

    User.objects.create_user(
        email="test@example.com",
        username="testuser",
        password="12345678",
    )

    response = client.post("/api/v1/auth/login/", {
        "email": "test@example.com",
        "password": "12345678",
    })

    assert response.status_code == 200
    assert "access" in response.data
    assert "refresh" in response.data
