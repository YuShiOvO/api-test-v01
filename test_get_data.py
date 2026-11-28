import pytest
import requests
import json
import time

with open("query_cases.json") as f:
    CASES = json.load(f)

@pytest.fixture(scope="session")
def base_url():
    return "http://127.0.0.1:8000"
@pytest.fixture(scope="session")
def created_user(base_url):
    name = f"test_query_{int(time.time())}"
    resp = requests.post(f"{base_url}/register", json={"name": name,"age":20, "password": "123456"})
    assert resp.status_code == 201
    return {"id": resp.json()["user_id"], "name": name}

@pytest.mark.parametrize("case",CASES,ids=[x["name"] for x in CASES])
def test_get_user(base_url, created_user,case):
    path_id = str(case["id"].replace("{user_id}",str(created_user["id"])))

    resp = requests.get(f"{base_url}/users/{path_id}")
    assert resp.status_code == case["expect"]