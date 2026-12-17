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
#新增allure自动化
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

from loaders import load_cases
CASES_MAP = {
    "test_register":"register_cases.yaml",
    "test_login":"login_cases.yaml",
    "test_get_user":"query_cases.yaml",
}
def pytest_generate_tests(metafunc):
    if "case" in metafunc.fixturenames:
        filename = CASES_MAP.get(metafunc.definition.name)
        if filename:
            cases = load_cases(filename)
            metafunc.parametrize("case",cases,ids=[c["name"]for c in cases])
