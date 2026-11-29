
import time
import requests
import json
import pytest

with open("login_cases.json","r") as f:
    CASES = json.load(f)

@pytest.fixture(scope="session")
def login_user(base_url,cilent):
    name = f"test_login_{int(time.time())*1000}"
    resp = cilent.post(f"{base_url}/register",json={"name":name,"age":22,"password":"123456"})
    assert resp.status_code == 201,resp.text
    return name
@pytest.mark.parametrize("case",CASES,ids=[x['name'] for x in CASES])
def test_login(base_url,case,cilent,login_user):
    body = dict(case["body"])
    if "{login_user}" in body.get("name",""):
        body["name"] = body["name"].replace("{login_user}",login_user)
    resp = requests.post(f"{base_url}/login",json=body)
    assert resp.status_code == case["expect"]
