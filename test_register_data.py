import requests
import json
import pytest
import time

with open("register_cases.json") as f:
    CASES=json.load(f)
@pytest.fixture(scope="session")
def base_url():
    return "http://127.0.0.1:8000"

@pytest.mark.parametrize("case", CASES,ids=[c['name'] for c in CASES])
def test_login(base_url, case):
    body = dict(case["body"])
    if case.get("unique"):
        body["name"] = f"{body['name']}_{int(time.time()*1000)}"

    resp = requests.post(f"{base_url}/register", json=case["body"])
    assert resp.status_code == case["expect"],f"[{case['name']}]状态码错误"