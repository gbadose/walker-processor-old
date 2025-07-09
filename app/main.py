from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.models import ItemRecord
from app.services import amazon, dell, verizon, viewpoint
from app.config import USE_MOCK


app = FastAPI(title="Processor Walker")


# Allow local frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/barcode")
async def ingest_barcode(data: ItemRecord):
    # Save record with status pending
    return {"status": "record received"}


@app.post("/run-etl")
async def run_etl():
    records = []
    records += amazon.fetch_orders(USE_MOCK)
    records += dell.fetch_orders(USE_MOCK)
    records += verizon.fetch_orders(USE_MOCK)

    # Save each record with status PENDING database
    return {"processed": len(records)}
