import pymysql
def get_conn():
    return pymysql.connect(
        host='127.0.0.1',
        user='root',
        password='8888',
        database='test_db',
        charset='utf8'
    )