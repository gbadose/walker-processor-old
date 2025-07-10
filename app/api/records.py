from fastapi import APIRouter, Depends, HTTPException
from app.db.database import SessionLocal
from app.db.models import StatusEnum
from app.models import ItemRecord
from app.services.db_service import save_record, get_all_records, update_record_status

router = APIRouter(prefix="/records", tags=["Records"])


async def get_db():
    async with SessionLocal() as db:
        yield db


@router.post("/")
async def create_record(record: ItemRecord, db=Depends(get_db)):
    result = await save_record(record, db)
    if not result:
        raise HTTPException(
            status_code=400, detail="Record already exists or insert failed.")
    return result


@router.get("/")
async def list_records(db=Depends(get_db)):
    return await get_all_records(db)


@router.put("/{record_id}/status")
async def approve_or_deny_record(record_id: int, status: StatusEnum, decision_by: str, db=Depends(get_db)):
    updated = await update_record_status(record_id, status, decision_by, db)
    if not updated:
        raise HTTPException(status_code=404, detail="Record not found.")
    return updated
