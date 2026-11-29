import pymysql
def get_conn():
    conn = pymysql.connect(
        host="127.0.0.1",
        user="root",
        password="8888",
        database="test_db",
        charset="utf8",
        autocommit=True,
    )
    return conn