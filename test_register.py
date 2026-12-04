import pytest
import requests
import time
import json
import allure

with open("register_cases.json") as f:
    CASES = json.load(f)
# @allure.feature("用户注册")
# @allure.story("注册接口")
# @allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("case", CASES,ids=[x["name"] for x in CASES])
def test_register(base_url,client,case):
   with allure.step(f"发送注册请求:{case['name']}"):
       body = dict(case["body"])
       if case.get("unique"):
            body["name"] = f"{body['name']}_{int(time.time())*1000}"
       if case.get("repeat"):
            client.post(f"{base_url}/register",json=body)
       resp = client.post(f"{base_url}/register",json=body)
   with allure.step(f"校验状态码"):
       assert resp.status_code == case["expect"]