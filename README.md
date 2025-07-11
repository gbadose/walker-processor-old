# walker-processor

## Development

### Prerequisites
- Python 3.11+
- `pip`

### Installing dependencies

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Running the Backend

```bash
uvicorn app.main:app --reload
```

### Running the Frontend

The frontend is built with [NiceGUI](https://nicegui.io/).

```bash
# ensure dependencies are installed (see above)
python frontend/main.py
```

By default the frontend expects the backend to be available at
`http://localhost:8000`. When running via Docker Compose this value is
provided automatically using the `API_URL` environment variable.

### Docker Compose

To start the complete stack with PostgreSQL, backend and frontend use:

```bash
docker-compose up --build
```

This exposes the frontend on port `3000` and the backend on port `8000`.
