import hashlib

from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel,Field

from db import get_conn
app= FastAPI()

class RegisterIn(BaseModel):
    name: str = Field(min_length=1,max_length=50,description="User's name")
    age: int = Field(ge=0,le=100,description="User's age")
    password: str = Field(min_length=6,max_length=20,description="User's password")

def hash_password(password: str)->str:
    return hashlib.sha256(password.encode()).hexdigest()

@app.post("/register",status_code=201)
def register_user(data: RegisterIn):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id FROM users WHERE name = %s",(data.name,))
            if cur.fetchone():
                raise HTTPException(status_code=409,detail="用户已存在")
            cur.execute("INSERT INTO users(name,age,password) VALUES(%s,%s,%s)",(data.name,data.age,hash_password(data.password),))
            conn.commit()
            return {"ok":True,"user_id":cur.lastrowid}
    finally:
        conn.close()

class LoginIn(BaseModel):
    name:str
    password:str
@app.post("/login")
def login_user(data: LoginIn):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id,name,age FROM users WHERE name = %s AND password=%s",(data.name,hash_password(data.password),))
            row = cur.fetchone()
            if not row:
                raise HTTPException(status_code=401, detail="User not found or Password is incorrect")

            return {"ok": True, "user_id": row[0],"token":"token-placeholder"}

    finally:
        conn.close()
@app.get("/users/{user_id}")
def get_user(user_id: int=Path(gt=0)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM users WHERE id = %s",(user_id,))
            row = cur.fetchone()
            if not row:
                raise HTTPException(status_code=404, detail="User not found or Password is incorrect")
            return {"id":row[0],"name":row[1],"age":row[2]}
    finally:
        conn.close()
#@app.post("/users")
# def create_users(user: User):
#     global nxet_id
#     record = {"id":nxet_id,**user.model_dump()}
#     users.append(record)
#     nxet_id+=1
#     return { "ok":True,"user":record,"count":len(users)}
#  @app.get("/users")
# def list_users():
#     return users
#
# @app.get("/users/{user_id}")
# def get_user(user_id: int):
#     for u in users:
#         if u["id"] == user_id:
#             return u
#     raise HTTPException(status_code=404,detail="User not found")

