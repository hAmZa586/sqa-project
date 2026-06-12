from unittest.mock import Mock
from utils.api_client import APIClient


def test_get_users(monkeypatch):
    fake_response = Mock()
    fake_response.status_code = 200

    def fake_get(url):
        assert "dummyjson.com/users" in url
        return fake_response

    monkeypatch.setattr("requests.get", fake_get)
    api = APIClient()
    res = api.get_users()
    assert res.status_code == 200


def test_get_user_by_id(monkeypatch):
    fake_response = Mock()
    fake_response.status_code = 200

    def fake_get(url):
        assert "dummyjson.com/users/2" in url
        return fake_response

    monkeypatch.setattr("requests.get", fake_get)
    api = APIClient()
    res = api.get_user(2)
    assert res.status_code == 200


def test_get_users_handles_error(monkeypatch):
    fake_response = Mock()
    fake_response.status_code = 500

    def fake_get(url):
        assert "dummyjson.com/users" in url
        return fake_response

    monkeypatch.setattr("requests.get", fake_get)
    api = APIClient()
    res = api.get_users()
    assert res.status_code == 500
