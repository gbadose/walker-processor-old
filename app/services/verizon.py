from app.models import ItemRecord
from app.utils.common import load_mock_data


def fetch_orders(use_mock: bool) -> list[ItemRecord]:
    if use_mock:
        data = load_mock_data("verizon_mock.json")
        return [ItemRecord(**item) for item in data]
    else:
        # TODO: Implement real fetch
        return []
