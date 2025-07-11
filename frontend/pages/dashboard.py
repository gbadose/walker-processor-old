from nicegui import ui
import httpx

API_BASE_URL = 'http://backend:8000'

sources = ['Amazon', 'Dell', 'Verizon', 'Returned']
records = []
selected_source = sources[0]
show_only_approved = False

cards_container = None  # <--- this holds the card container element


async def fetch_records():
    global records
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(f'{API_BASE_URL}/records/')
            if response.status_code == 200:
                records = response.json()
            else:
                ui.notify(
                    f'Failed to fetch records: {response.status_code}', type='negative')
    except Exception as e:
        ui.notify(f'Error: {e}', type='negative')


async def update_status(record_id, status):
    async with httpx.AsyncClient() as client:
        await client.put(f'{API_BASE_URL}/records/{record_id}/status', params={
            'status': status,
            'decision_by': 'frontend',
        })
    await fetch_records()
    render_cards()


def render_cards():
    cards_container.clear()
    filtered = [
        r for r in records
        if r['source'] == selected_source and (not show_only_approved or r['status'] == 'APPROVED')
    ]
    if not filtered:
        with cards_container:
            ui.label('No records found').classes('text-gray-400 italic')
        return

    with cards_container:
        with ui.grid(columns=3).classes('gap-4 p-4'):
            for r in filtered:
                with ui.card().tight():
                    ui.label(f"📦 {r['item_name']}").classes(
                        'text-lg font-bold')
                    ui.label(f"{r['model']} | SN: {r['serial_number']}")
                    ui.label(f"Order #: {r['order_number']}")
                    ui.label(f"Purchased: {r['date_purchased']}")
                    ui.label(f"Delivery: {r['delivery_date']}")
                    ui.label(f"Status: {r['status']}").classes('text-xs mt-2')

                    if r['status'] == 'PENDING':
                        with ui.row():
                            ui.button('✅ Approve', on_click=lambda e,
                                      rid=r['id']: update_status(rid, 'APPROVED'))
                            ui.button('❌ Deny', color='red', on_click=lambda e,
                                      rid=r['id']: update_status(rid, 'DENIED'))


def switch_tab(source):
    global selected_source
    selected_source = source
    render_cards()


def show_dashboard():
    global cards_container, selected_source, show_only_approved

    with ui.header().classes('justify-between items-center px-4 py-3 bg-slate-900 text-white shadow'):
        with ui.row().classes('items-center gap-4'):
            ui.image('static/favicon.ico').classes('w-8 h-8')
            ui.label('Records Dashboard').classes('text-xl font-bold')
        with ui.row().classes("items-center ml-auto"):
            ui.button("🌙 Toggle Dark Mode",
                      on_click=lambda: ui.dark_mode().toggle())

    with ui.row().classes('items-center p-4 gap-6'):
        ui.label('Source:')
        for s in sources:
            ui.button(
                s,
                on_click=lambda e, src=s: switch_tab(src),
                color='primary' if s == selected_source else 'default',
            ).props('flat').classes('text-blue' if s == selected_source else 'text-black bg-gray-100')

        ui.button('🔄 Refresh', on_click=lambda: ui.run_task(load_and_render))

    ui.separator()
    ui.label().bind_text_from(lambda: f'Records from: {selected_source}').classes(
        'text-lg font-semibold p-2')

    global cards_container
    cards_container = ui.column().classes('p-4')

    async def load_and_render():
        await fetch_records()
        render_cards()

    ui.timer(0.1, load_and_render, once=True)
