import time
import requests
import pytest



def test_delete_existing_user(base_url,client):
    resp = client.post(f"{base_url}/register",json={"name":f"del_login_user_{int(time.time())}","age":20,"password":"123456"})
    uid = resp.json()["user_id"]
    r = client.delete(f"{base_url}/users/{uid}")
    assert r.status_code == 204
    assert client.get(f"{base_url}/users/{uid}").status_code == 404

def test_delete_no_exist(base_url,client):
    assert client.delete(f"{base_url}/users/999999999").status_code == 404