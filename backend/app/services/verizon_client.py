import os 
import requests

MOCK_MODE = os.getenv("MOCK_MODE", "false").lower() == "true"

def fetch_verizon_purchases():
    if MOCK_MODE:
        # Return mock data if in mock mode
        return [
            {
                "item_name": "Verizon iPhone 15",
                "model": "iPhone 15",
                "year": 2024,
                "serial_number": "SNVZW1010",
                "date_purchased": "2024-03-15",
                "order_number": "VZW12345",
                "delivery_date": "2024-03-18",
                "comments": "Upgrade order"
            },
            {
                "item_name": "Verizon Samsung Galaxy S23",
                "model": "Galaxy S23",
                "year": 2023,
                "serial_number": "SNVZW2020",
                "date_purchased": "2023-07-10",
                "order_number": "VZW54321",
                "delivery_date": "2023-07-12",
                "comments": "Lost device replacement"
            }
        ]
    else:
        """Fetch Verizon purchases using the Verizon API."""
        headers = {"Authorization": f"Bearer {os.getenv('VERIZON_API_KEY')}"}
        response = requests.get(f"{os.getenv('VERIZON_API_BASE_URL', 'https://api.verizon.com')}/purchases", headers=headers)
        if response.status_code == 200:
            return response.json()
        else:
            response.raise_for_status()