# Commmand to run server
"""python -m uvicorn main:app --reload"""

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"Message": "WELCOME TO WHERE TO LIVE API 1.0"}