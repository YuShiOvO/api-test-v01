import hashlib
from fastapi import FastAPI,HTTPException
from db import get_conn
from pydantic import BaseModel,Field

app = FastAPI()

class RegisterIn(BaseModel):
    name:str = Field(min_length=1,max_length=50,description="User's name")
    age:int = Field(ge=0,le=150,description="User's age")
    password:str = Field(min_length=6,max_length=20,description="User's password")

def hash_password(password:str)->str:
    return hashlib.sha256(password.encode()).hexdigest()

@app.post("/register",status_code=201)
def register(data:RegisterIn):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id FROM users WHERE name = %s",(data.name,))
            if cur.fetchone():
                raise HTTPException(status_code=409,detail="Username already exists")
            cur.execute("INSERT INTO users(name,age,password) VALUES(%s,%s,%s)",(data.name,data.age,hash_password(data.password),))
            conn.commit()
            return {"ok":True,"user_id":cur.lastrowid}
    finally:
        cur.close()