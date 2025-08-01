from fastapi import FastAPI, APIRouter, HTTPException
from app.db.models import Base
from app.db.session import engine
import os
from app.services.dell_client import fetch_dell_purchases
from app.services.ingest_dell_purchases import ingest_dell_purchases

DATABASE_URL = os.environ["DATABASE_URL"]
Base.metadata.create_all(bind=engine)

router = APIRouter()


@router.post("/sync/dell")
def sync_dell_purchases():
    try:
        purchases = fetch_dell_purchases()
        ingest_dell_purchases(purchases)
        return {"message": "Dell purchases synced successfully.", "records_synced": len(purchases)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

app = FastAPI()



@app.get("/health")
def health():
    return {"status": "ok"}


@router.get("/mock/dell/purchases")
def mock_dell_purchases():
    return [
        {
            "item_name": "Dell Latitude 5440",
            "serial_number": "SNDELL1234",
            "model": "5440",
            "year": 2023
        }
    ]