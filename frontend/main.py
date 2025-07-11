from nicegui import ui
from frontend.pages.dashboard import show_dashboard

ui.dark_mode().enable()


@ui.page("/")
def index():
    show_dashboard()


ui.run(
    title="Records Dashboard",
    favicon='static/favicon.ico',
    storage_secret='supersecret',
    reload=False,
    port=8080,
)
