# app/utils/email_parser_gmail.py
import os
import base64
import re
from datetime import datetime
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from bs4 import BeautifulSoup
from models import ItemRecord
from loguru import logger

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def get_gmail_service():
    creds = None
    if os.path.exists("token.json"):
        from google.oauth2.credentials import Credentials
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def extract_from_email(msg_payload: str) -> ItemRecord:
    try:
        # Parse plain text or HTML
        soup = BeautifulSoup(msg_payload, "html.parser")
        text = soup.get_text()

        item_name = re.search(r"Item Name[:\s]+(.+)", text)
        model = re.search(r"Model[:\s]+(.+)", text)
        serial = re.search(r"Serial Number[:\s]+(.+)", text)
        order = re.search(r"Order Number[:\s]+(.+)", text)
        delivery = re.search(r"Delivery Date[:\s]+(.+)", text)

        return ItemRecord(
            source="Amazon",
            item_name=item_name.group(1).strip() if item_name else "Unknown",
            model=model.group(1).strip() if model else "Unknown",
            year=datetime.today().year,
            serial_number=serial.group(1).strip() if serial else "Unknown",
            date_purchased=datetime.today().date(),
            order_number=order.group(1).strip() if order else "Unknown",
            delivery_date=datetime.strptime(
                delivery.group(1).strip(), "%Y-%m-%d").date()
            if delivery else datetime.today().date()
        )
    except Exception as e:
        logger.error(f"Failed to extract record from email: {e}")
        raise


def fetch_amazon_from_gmail():
    try:
        service = get_gmail_service()
        results = service.users().messages().list(
            userId='me', q="subject:Amazon order").execute()
        messages = results.get('messages', [])
        records = []

        for m in messages[:5]:
            msg = service.users().messages().get(
                userId='me', id=m['id'], format='full').execute()
            parts = msg['payload'].get('parts')
            if parts:
                for part in parts:
                    if part['mimeType'] in ['text/plain', 'text/html']:
                        data = part['body'].get('data')
                        if data:
                            body = base64.urlsafe_b64decode(
                                data).decode(errors='ignore')
                            records.append(extract_from_email(body))
                        break
            else:
                data = msg['payload']['body'].get('data', '')
                if data:
                    body = base64.urlsafe_b64decode(
                        data.encode()).decode(errors='ignore')
                    records.append(extract_from_email(body))

        return records
    except Exception as e:
        logger.error(f"Failed to fetch emails from Gmail: {e}")
        return []
