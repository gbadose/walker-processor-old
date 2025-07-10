from sqlalchemy.future import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models import Record, StatusEnum
from datetime import datetime


async def save_record(record_data: dict, db: AsyncSession):
    try:
        record = Record(**record_data.dict())
        db.add(record)
        await db.commit()
        await db.refresh(record)
        return record
    except IntegrityError:
        await db.rollback()
        return None


async def get_all_records(db: AsyncSession):
    result = await db.execute(select(Record))
    return result.scalars().all()


async def update_record_status(record_id: int, status: StatusEnum, decision_by: str, db: AsyncSession):
    result = await db.execute(select(Record).where(Record.id == record_id))
    record = result.scalar_one_or_none()
    if not record:
        return None

    record.status = status
    record.decision_by = decision_by
    record.decision_at = datetime.utcnow()
    await db.commit()
    await db.refresh(record)
    return record
