import pytest
import pymysql
import requests
from db import get_conn


@pytest.fixture(scope="session")
def base_url():
    return "http://127.0.0.1:8000"
@pytest.fixture(scope="session")
def cilent():
    s = requests.Session()
    yield s
    s.close()
@pytest.fixture()
def db():
    conn = get_conn()
    yield conn
    conn.close()