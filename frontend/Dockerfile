# ./frontend/Dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY ./frontend /app

RUN pip install --no-cache-dir nicegui httpx

EXPOSE 8080
CMD ["python", "main.py"]
