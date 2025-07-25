from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()


class VendorRecord(Base):
    __tablename__ = "vendor_items"
    id = Column(Integer, primary_key=True)
    source = Column(String, nullable=False)
    item_name = Column(String, nullable=False)
    model = Column(String, nullable=False)
    year = Column(Integer, nullable=False)
    serial_number = Column(String, nullable=False, unique=True)
    date_purchased = Column(Date, nullable=False)
    order_number = Column(String, nullable=False)
    delivery_date = Column(Date, nullable=False)
    status = Column(String, nullable=False)
    location = Column(String, nullable=False)
    equipment_code = Column(String, nullable=False)
    type = Column(String, nullable=False)
    category = Column(String, nullable=False)
    department = Column(String, nullable=False)
    last_synced= Column(DateTime, nullable=False)
    comments = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=Column(DateTime, server_default='CURRENT_TIMESTAMP'))
    updated_at = Column(DateTime, nullable=False, default=Column(DateTime, server_default='CURRENT_TIMESTAMP', onupdate='CURRENT_TIMESTAMP'))
    returns = relationship("ReturnRecord", back_populates="vendor_record")
    audit_logs = relationship("AuditLog", back_populates="vendor_record")


class ReturnRecord(Base):
    __tablename__ = "return_items"
    id = Column(Integer, primary_key=True)
    vendor_record_id = Column(Integer, ForeignKey('vendor_items.id'), nullable=False)
    user_id = Column(Integer, ForeignKey('users.emp_id'), nullable=False)
    return_date = Column(Date, nullable=False)
    barcode = Column(String, nullable=False)
    status = Column(String, nullable=False)
    return_condition = Column(String, nullable=False)
    comments = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, default=Column(DateTime, server_default='CURRENT_TIMESTAMP'))
    vendor_item = relationship("VendorRecord", back_populates="returns")
    user = relationship("User", back_populates="returns_records")


class User(Base):
    __tablename__ = "users"
    emp_id = Column(Integer, primary_key=True)
    username = Column(String, nullable=False, unique=True)
    display_name = Column(String, nullable=False)
    email = Column(String, nullable=True, unique=True)
    created_at = Column(DateTime, nullable=False, default=Column(DateTime, server_default='CURRENT_TIMESTAMP'))
    returns_records = relationship("ReturnRecord", back_populates="user")
    audit_logs = relationship("AuditLog", back_populates="user")



class AuditLog(Base):
    __tablename__ = "audit_log"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.emp_id'), nullable=False)
    action = Column(String, nullable=False)
    vendor_record_id = Column(Integer, ForeignKey('vendor_items.id'), nullable=False)
    details = Column(Text, nullable=True)
    timestamp = Column(DateTime, nullable=False, default=Column(DateTime, server_default='CURRENT_TIMESTAMP'))
    user = relationship("User", back_populates="audit_logs")
    vendor_record = relationship("VendorRecord", back_populates="audit_logs")




