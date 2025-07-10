from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import asyncio
from app.db.database import engine, Base
from app.models import ItemRecord
from app.services import amazon, dell, verizon, viewpoint
from app.config import USE_MOCK
from app.api import records

app = FastAPI(title="Processor Walker")
app.include_router(records.router)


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


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
