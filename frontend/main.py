from nicegui import ui
from frontend.dashboard import show_dashboard

ui.dark_mode().enable()
ui.page("/", show_dashboard)

ui.run(
    title="Records Dashboard",
    favicon='static/favicon.ico',
    storage_secret='supersecret',
    reload=False,  # Set to True for local hot reload
    port=8080,
)
