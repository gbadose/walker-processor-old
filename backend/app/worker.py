import time
from app.services.dell_client import fetch_dell_purchases
from app.services.ingest_dell_purchases import ingest_dell_purchases

def run_worker():
    while True:
        print("Starting Dell sync...")
        try:
            purchases = fetch_dell_purchases()
            ingest_dell_purchases(purchases)
            print(f"Synced {len(purchases)} Dell records.")
        except Exception as e:
            print(f"Error syncing Dell: {e}")
        time.sleep(60 * 30)  # every 30 minutes

if __name__ == "__main__":
    run_worker()
