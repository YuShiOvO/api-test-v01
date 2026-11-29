import pytest
import requests
import time
import json

with open("register_cases.json") as f:
    CASES = json.load(f)

@pytest.mark.parametrize("case", CASES,ids=[x["name"] for x in CASES])
def test_register(base_url,cilent,case):
    body = dict(case["body"])
    if case.get("unique"):
        body["name"] = f"{body['name']}_{int(time.time())*1000}"
    if case.get("repeat"):
        cilent.post(f"{base_url}/register",json=body)
    resp = requests.post(f"{base_url}/register",json=body)
    assert resp.status_code == case["expect"]