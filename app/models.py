from pydantic import BaseModel, Field
from datetime import date
from typing import Optional


class ItemRecord(BaseModel):
    source: str  # Amazon, Dell, Verizon, Barcode
    item_name: str
    model: str
    year: int
    serial_number: str
    date_purchased: date
    order_number: Optional[str] = None
    delivery_date: Optional[date] = None


class RecordInDB(ItemRecord):
    id: int
    status: str
    decision_by: Optional[str] = None
    decision_date: Optional[date] = None

    class Config:
        orm_mode = True
