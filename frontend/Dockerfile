FROM python:3.11-slim

WORKDIR /app

# Install NiceGUI and other deps
COPY frontend/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy entire frontend app
COPY frontend /app/frontend

# Set PYTHONPATH so `frontend.pages.dashboard` can be found
ENV PYTHONPATH=/app

EXPOSE 8080

CMD ["python", "frontend/main.py"]
