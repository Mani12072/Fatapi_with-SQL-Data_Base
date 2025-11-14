from fastapi import FastAPI
import uvicorn
from router import dbusers
from db import create_db_and_table


app=FastAPI()


@app.on_event("startup")
def start():
    create_db_and_table()

app.include_router(dbusers.router)


