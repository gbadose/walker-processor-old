# app/utils/email_parser_outlook_fastapi.py
import os
import requests
import msal
from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from models import ItemRecord
from datetime import datetime

router = APIRouter()

CLIENT_ID = os.getenv("OUTLOOK_CLIENT_ID")
CLIENT_SECRET = os.getenv("OUTLOOK_CLIENT_SECRET")
TENANT_ID = os.getenv("OUTLOOK_TENANT_ID")
AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"
SCOPE = ["User.Read", "Mail.Read"]
REDIRECT_URI = "http://localhost:8000/outlook/callback"


def build_msal_app(cache=None):
    return msal.ConfidentialClientApplication(
        CLIENT_ID, authority=AUTHORITY, client_credential=CLIENT_SECRET, token_cache=cache
    )


@router.get("/outlook/login")
def outlook_login(request: Request):
    msal_app = build_msal_app()
    flow = msal_app.initiate_auth_code_flow(SCOPE, redirect_uri=REDIRECT_URI)
    request.session["flow"] = flow
    return RedirectResponse(flow["auth_uri"])


@router.get("/outlook/callback")
def outlook_callback(request: Request):
    flow = request.session.get("flow", {})
    msal_app = build_msal_app()
    result = msal_app.acquire_token_by_auth_code_flow(
        flow, dict(request.query_params))

    if "access_token" not in result:
        return {"error": "Token acquisition failed", "details": result}

    access_token = result["access_token"]
    headers = {"Authorization": f"Bearer {access_token}"}
    endpoint = "https://graph.microsoft.com/v1.0/me/messages?$search=order"
    resp = requests.get(endpoint, headers=headers).json()

    records = []
    for msg in resp.get("value", [])[:5]:
        record = ItemRecord(
            source="Outlook",
            item_name="Test Item",
            model="Model Y",
            year=2024,
            serial_number="OUT-SECURE",
            date_purchased=datetime.today().date(),
            order_number="ORD-SECURE-01",
            delivery_date=datetime.today().date()
        )
        records.append(record)

    return {"records": [r.dict() for r in records]}
