from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.db.db import connect_to_db, close_db_connection

@asynccontextmanager
async def lifespan(app: FastAPI):
    connect_to_db()
    yield
    close_db_connection()