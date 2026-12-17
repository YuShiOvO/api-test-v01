import pytest
import requests
import json
import time
# from loaders import load_cases
#
# CASES = load_cases("query_cases.yaml")


@pytest.fixture(scope="session")
def created_user(base_url,client):
    name = f"test_query_{int(time.time())}"
    resp = client.post(f"{base_url}/register", json={"name": name,"age":20, "password": "123456"})
    assert resp.status_code == 201
    return {"id": resp.json()["user_id"], "name": name}

# @pytest.mark.parametrize("case",CASES,ids=[x["name"] for x in CASES])
def test_get_user(base_url, created_user,case,client):
    path_id = str(case["id"].replace("{user_id}",str(created_user["id"])))
    resp = client.get(f"{base_url}/users/{path_id}")
    assert resp.status_code == case["expect"]