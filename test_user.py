import pytest
import requests

@pytest.fixture(scope="session")
def base_url():
    return "http://127.0.0.1:8000"

def test_create_user(base_url):
    resp = requests.post(f"{base_url}/users",json={"name":"test","age":10})
    assert resp.status_code == 200
    assert resp.json()["ok"] is True

def test_list_user(base_url):
    resp = requests.get(f"{base_url}/users")
    assert resp.status_code == 200
    assert len(resp.json()) >=1

def test_create_user_missing_field(base_url):
    resp = requests.post(f"{base_url}/users",json={"name":"only_name"})
    assert resp.status_code == 422

def test_create_user_wrong_type(base_url):
    resp = requests.post(f"{base_url}/users",json={"name":"wrong_type","age":"abc"})
    assert resp.status_code == 422

def test_age_negative(base_url):
    resp = requests.post(f"{base_url}/users",json={"name":"test","age":-1})
    assert resp.status_code == 422

def test_age_empty(base_url):
    resp = requests.post(f"{base_url}/users",json={"name":"","age":20})
    assert resp.status_code == 422

def test_age_too_long(base_url):
    resp = requests.post(f"{base_url}/users",json={"name":"1"*51,"age":10})
    assert resp.status_code == 422

def test_get_user_success(base_url):
    created = requests.post(f"{base_url}/users",json={"name":"查询用","age":30})
    user_id = created.json()["user"]["id"]

    resp = requests.get(f"{base_url}/users/{user_id}")
    assert resp.status_code == 200
    assert resp.json()["name"] == "查询用"

def test_get_user_not_found(base_url):
    resp = requests.get(f"{base_url}/users/99999")
    assert resp.status_code == 404
    assert resp.json()["detail"] == "User not found"

def test_get_user_invalid_id(base_url):
    resp = requests.get(f"{base_url}/users/abc")
    assert resp.status_code == 422