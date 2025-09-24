from fastapi import FastAPI
from .database import engine, Base

from router import admin
from router import boards
from router import lists

Base.metadata.create_all(bind=engine)

app = FastAPI(title="TaskBoard API")

app.include_router(admin.router)
app.include_router(boards.router)
app.include_router(lists.router)