from fastapi import FastAPI
from app.db.models import Base
from app.db.session import engine
import os

DATABASE_URL = os.environ["DATABASE_URL"]
Base.metadata.create_all(bind=engine)

app = FastAPI()
@app.get("/health")
def health():
    return {"status": "ok"}