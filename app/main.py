from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db

from app.api.users import router as user_router

from app.models.base import Base
from app.models.user import User
from app.core.database import engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user_router)

@app.get("/")
def home():
    return {
        "message": "InventoryHub API"
    }

@app.get("/health")
def health(db: Session = Depends(get_db)):
    return {
        "status": "ok"
    }