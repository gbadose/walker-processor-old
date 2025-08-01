import os
import requests

MOCK_MODE = os.getenv("MOCK_MODE", "false").lower() == "true"
VIEWPOINT_BASE = os.getenv("VIEWPOINT_BASE", "https://viewpoint.mycorp.com/api")
VIEWPOINT_KEY = os.getenv("VIEWPOINT_KEY", "demo_key")

def sync_to_viewpoint(payload):
    if MOCK_MODE:
        print(f"MOCK: Syncing to ViewPoint with payload: {payload}")
        return {"status": "success", "details": payload}
    else:
        url = f"{VIEWPOINT_BASE}/sync"
        headers = {
            "Authorization": f"Bearer {VIEWPOINT_KEY}",
            "Content-Type": "application/json"
        }
        resp = requests.post(url, headers=headers, json=payload, timeout=10)
        resp.raise_for_status()
        return resp.json()
