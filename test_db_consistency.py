import time

import pymysql
import pytest
import requests


@pytest.fixture(scope="session")
def base_url():
    return "http://127.0.0.1:8000"
@pytest.fixture()
def db():
    conn = pymysql.connect(
        host="127.0.0.1",
        user="root",
        password="8888",
        database="test_db",
        charset="utf8",
        autocommit=True,
    )
    yield conn
    conn.close()

def _count_user(db,name:str)->str:
    with db.cursor() as cur:
        cur.execute("SELECT COUNT(*) FROM users WHERE name = %s",(name,))
        return cur.fetchone()[0]

def test_register_creates_record(base_url,db):
    """正常注册"""
    name = f"test_consis_{int(time.time()*1000)}"
    resp = requests.post(f"{base_url}/register", json={"name":name,"age":18,"password":"123456"},)
    assert resp.status_code == 201
    #验证数据库里有且只有一条
    assert _count_user(db,name)==1
    #密码不是明文
    with db.cursor() as cur:
        cur.execute("SELECT password FROM users WHERE name = %s",(name,))
        pwd = cur.fetchone()[0]
    assert pwd != "123456"
    assert len(pwd)==64

def test_duplicate_register_no_new_record(base_url,db):
    """重复注册（409）——>数据库记录数不变"""
    name = f"test_dup_{int(time.time()*1000)}"
    body = {"name":name,"age":18,"password":"123456"}
    """一次注册"""
    requests.post(f"{base_url}/register", json=body)
    before = _count_user(db,name)
    """二次重复注册"""
    resp = requests.post(f"{base_url}/register", json=body)
    assert resp.status_code == 409
    after = _count_user(db, name)
    assert before == after == 1

def test_invalid_register_no_record(base_url,db):
    """参数非法（422）——>数据库不能加"""
    name = f"test_invalid_{int(time.time()*1000)}"
    resp = requests.post(f"{base_url}/register", json={"name":name,"age":-1,"password":"123456"}) #age为负数非法

    assert resp.status_code == 422

    assert _count_user(db,name)==0