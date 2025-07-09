import json
from pathlib import Path


def load_mock_data(filename: str):
    path = Path(__file__).parent.parent / "mock_data" / filename
    with open(path, "r") as f:
        return json.load(f)
