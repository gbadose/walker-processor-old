from fastapi import FastAPI, APIRouter, HTTPException
from app.services.return_mgmt import look_up_by_barcode


router = APIRouter()

@router.get("/lookup-barcode/{barcode}")

def api_lookup_barcode(barcode: str):
    """Look up a barcode in the Return Management system."""
    try:
        result = look_up_by_barcode(barcode)
        if not result:
            raise HTTPException(status_code=404, detail="Barcode not found")
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))