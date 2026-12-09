from fastapi import FastAPI, Depends
from app.core.config import settings

from datetime import datetime
from typing import Annotated

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from app.db.session import get_db


# app = FastAPI(title="Job Tracker")
app = FastAPI(title=settings.app_name) # now this is dynamic

async def get_time():
    return datetime.now().strftime("%H:%M:%S")


@app.get("/")
async def home():
    return {"message": "Welcome to the Job Tracker API", "user": settings.POSTGRES_USER}

@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"status": "OK", "database": "OK"}

@app.get("/time")
async def show_time(now: Annotated[str, Depends(get_time)]):
    # Get the current time as text, linke 14:35:20
    # now = datetime.now().strftime("%H:%M:%S")
    print(now)
    return {"message": f"Hello, it is {now}"}