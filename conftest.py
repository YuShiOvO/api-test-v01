import pytest
import pymysql
import requests
from db import get_conn


@pytest.fixture(scope="session")
def base_url():
    return "http://127.0.0.1:8000"
@pytest.fixture(scope="session")
def client():
    s = requests.Session()
    yield s
    s.close()
@pytest.fixture()
def db():
    conn = get_conn()
    yield conn
    conn.close()
#新增allure自动化与allure_uils.py二选一，这个版本使用conftest
import allure
FEATURE_MAP = {
    'register':'用户注册',
    'login':'用户登录',
    'get':'用户查询',
    'db_consistency':'数据一致性检测',
    'deleter':'用户删除'
}
SEVERITY_MAP = {
    'register': 'critical',
    'login': 'critical',
    'get': 'normal',
    'db_consistency': 'critical',
    'deleter': 'normal'
}
def pytest_collection_modifyitems(config,items):
    for item in items:
        fname = item.path.stem
        key = fname.replace("test_","")
        item.add_marker(allure.feature(FEATURE_MAP.get(key,key)))
        item.add_marker(allure.story(item.name))
        item.add_marker(allure.severity(SEVERITY_MAP.get(key,"normal")))