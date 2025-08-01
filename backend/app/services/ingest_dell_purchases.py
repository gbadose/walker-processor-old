from app.db.session import SessionLocal
from app.db.models import VendorRecord
from datetime import datetime
from datetime import datetime

def ingest_dell_purchases(purchases: list):
    db = SessionLocal()
    """Ingest Dell purchases into the database."""
    
    for item in purchases:
        # Create a new VendorRecord instance
        vendor_item = VendorRecord(
            source="Dell",
            item_name=item.get("item_name"),
            model=item.get("model"),
            year=item.get("year"),
            serial_number=item.get("serial_number"),
            date_purchased=item.get("date_purchased"),
            order_number=item.get("order_number"),
            delivery_date=item.get("delivery_date"),
            status=item.get("status"),
            location=item.get("location"),
            equipment_code=item.get("equipment_code"),
            type='E-Equipment',
            category='XITSpareEQ',
            department='015.10',  # Assuming a default department
            last_synced= item.get("last_synced"),
            comments=item.get("comments", ""),
            updated_at=item.get("updated_at") or datetime.utcnow()
            updated_at=item.get("updated_at"))
        
        exists = db.query(VendorRecord).filter_by(serial_number=vendor_item.serial_number).first()
        if exists:
            # Add the record to the session
            db.add(vendor_item)
    db.commit()
    db.close()
    print(f"Ingested {len(purchases)} Dell purchases into the database.")


