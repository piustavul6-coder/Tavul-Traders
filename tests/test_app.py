import pytest

from app import create_app


def test_app_creation():
    app = create_app()
    assert app is not None
    assert app.debug


def test_login_route_exists():
    app = create_app()
    with app.test_client() as client:
        response = client.get('/login')
        assert response.status_code == 200


def test_dashboard_redirects_without_login():
    app = create_app()
    with app.test_client() as client:
        response = client.get('/dashboard')
        assert response.status_code in (302, 401)
