import os
import requests

DELL_API_BASE_URL = os.getenv("DELL_API_BASE_URL", "https://api.dell.com")
DELL_API_KEY = os.getenv("DELL_API_KEY")
MOCK_MODE = os.getenv("MOCK_MODE", "false").lower() == "true"

def fetch_dell_purchases():
    
    if MOCK_MODE:
        # Return mock data if in mock mode
        return [
            {
                "source": "ReturnMgmt",
                "item_name": "Dell Latitude 5440",
                "serial_number": "SNDELL1234",
                "user": "jdoe",
                "date_returned": "2024-06-10",
                "status": "Factory Reset",
                "return_condition": "Good",
                "barcode": "BARCODE1234",
                "comments": "No visible damage"
            },
            {
                "source": "ReturnMgmt",
                "item_name": "Verizon Samsung Galaxy S23",
                "serial_number": "SNVZW2020",
                "user": "asmith",
                "date_returned": "2024-06-15",
                "status": "Factory Reset",
                "return_condition": "Scratched",
                "barcode": "BARCODE2020",
                "comments": "Minor scratches on screen"
            }
        ]
    else: 
        """Fetch Dell purchases using the Dell API."""
        headers = {"Authorization": f"Bearer {DELL_API_KEY}"}
        response = requests.get(f"{DELL_API_BASE_URL}/purchases", headers=headers)
        if response.status_code == 200:
            return response.json()
        else:
            response.raise_for_status()
        pass 

