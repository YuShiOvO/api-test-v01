import requests
import json
import pytest

with open("login_cases.json") as f:
    CASES=json.load(f)
@pytest.fixture(scope="session")
def base_url():
    return "http://127.0.0.1:8000"

@pytest.mark.parametrize("case", CASES,ids=[c['name'] for c in CASES])
def test_login(base_url, case):
    resp = requests.post(f"{base_url}/login", json=case["body"])
    assert resp.status_code == case["expect"]