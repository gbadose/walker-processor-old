from sqlalchemy import Column, Integer, String, Date, Enum
from sqlalchemy.orm import relationship
from app.db.database import Base
import enum


class StatusEnum(str, enum.Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    DENIED = "DENIED"


class Record(Base):
    __tablename__ = "records"

    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, index=True)
    item_name = Column(String)
    model = Column(String)
    year = Column(Integer)
    serial_number = Column(String, unique=True)
    date_purchased = Column(Date)
    order_number = Column(String)
    delivery_date = Column(Date)
    status = Column(Enum(StatusEnum), default=StatusEnum.PENDING)
    decision_by = Column(String, nullable=True)
    decision_at = Column(Date, nullable=True)
