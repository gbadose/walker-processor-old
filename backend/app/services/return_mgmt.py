import os 
import requests


MOCK_MODE = os.getenv("MOCK_MODE", "false").lower() == "true"
RETURN_MGMT_API_BASE_URL = os.getenv("RETURN_MGMT_API_BASE_URL", "https://api.returnmgmt.com")
RETURN_MGMT_API_KEY = os.getenv("RETURN_MGMT_API_KEY", "your_api_key_here")


def fetch_recent_returns():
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
            }
        ]
    else:
        """Fetch recent returns using the Return Management API."""
        headers = {"Authorization": f"Bearer {RETURN_MGMT_API_KEY}"}
        response = requests.get(f"{RETURN_MGMT_API_BASE_URL}/returns/recent", headers=headers)
        if response.status_code == 200:
            return response.json()
        else:
            response.raise_for_status()


def look_up_by_barcode(barcode: str):
    if MOCK_MODE:
        # Return mock data if in mock mode
        returns = fetch_recent_returns()
        for r in returns:
            if r["barcode"] == barcode:
                return r
        return None
    else:
        """Look up a return by barcode using the Return Management API."""
        url = f"{RETURN_MGMT_API_BASE_URL}/returns/{barcode}"
        headers = {"Authorization": f"Bearer {RETURN_MGMT_API_KEY}"}
        resp = requests.get(url, headers=headers)
        
        if resp.status_code == 200:
            return resp.json()
        else:
            return None