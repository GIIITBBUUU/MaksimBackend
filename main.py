from fastapi import FastAPI
from Maksim import funcMaksim

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello Gruppa640"}

@app.get("/version")
def version():
    return {"version": "0.1.640.1"}

@app.get("/funcFIO")
def get_funcMaksim(x: int, y: int):
    return {"result": funcMaksim(x, y)}
