from nicegui import ui
import httpx
import os
import asyncio

API_URL = os.getenv("API_URL", "http://localhost:8000/records/")


def show_dashboard():
    with ui.header().classes('items-center justify-between'):
        ui.label("📦 Records Dashboard").classes('text-2xl font-bold')
        ui.toggle(['Light', 'Dark'], value='Dark').on_change(
            lambda e: ui.dark_mode().enable()
            if e.value == 'Dark' else ui.dark_mode().disable()
        )

    tabs = ['Amazon', 'Dell', 'Verizon', 'Returned']
    tab_value = ui.state('Amazon')
    only_approved = ui.state(False)

    with ui.tabs(*tabs, value=tab_value.value).on_change(lambda e: tab_value.set(e.value)):
        pass

    ui.checkbox("View Only Approved").bind_value(only_approved)

    card_area = ui.column().classes(
        'grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mt-4')

    async def refresh_records():
        card_area.clear()
        with card_area:
            with ui.spinner(size='lg'):
                pass

        async with httpx.AsyncClient() as client:
            try:
                resp = await client.get(API_URL)
                resp.raise_for_status()
                records = resp.json()
            except Exception as e:
                card_area.clear()
                ui.label(f"Failed to load records: {e}").classes(
                    "text-red-500")
                return

        filtered = [r for r in records if r['source'] == tab_value.value]
        if only_approved.value:
            filtered = [r for r in filtered if r['status'] == 'APPROVED']

        card_area.clear()
        if not filtered:
            ui.label("No records found").classes(
                "text-gray-400 italic").bind_visibility_from(only_approved)

        for r in filtered:
            with ui.card().classes('shadow-lg p-4 rounded-xl'):
                ui.label(r['item_name']).classes('font-semibold')
                ui.label(f"{r['model']} | SN: {r['serial_number']}")
                ui.label(f"Order: {r['order_number']}")
                ui.label(f"Purchased: {r['date_purchased']}")
                ui.label(f"Delivery: {r['delivery_date']}")
                ui.label(f"Status: {r['status']}").classes('font-bold')

                if r['status'] == 'PENDING':
                    with ui.row():
                        ui.button("Approve", on_click=lambda _, id=r['id']: update_status(
                            id, 'APPROVED'), color='green')
                        ui.button("Deny", on_click=lambda _, id=r['id']: update_status(
                            id, 'DENIED'), color='red')

    async def update_status(record_id: int, status: str):
        async with httpx.AsyncClient() as client:
            await client.put(f"{API_URL}{record_id}/status", params={'status': status, 'decision_by': 'frontend'})
        await refresh_records()

    asyncio.create_task(refresh_records())
