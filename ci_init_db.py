import pymysql

conn = pymysql.connect(host="127.0.0.1", port=3306, user="root",
                       password="8888", database="test_db",
                       charset="utf8mb4")
with conn.cursor() as cur:
    cur.execute(open("schema.sql", encoding="utf-8").read())
conn.commit()
conn.close()
print("schema ok")