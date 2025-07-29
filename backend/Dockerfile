# Python Dockerfile for FastAPI application
FROM python:3.11-slim-bookworm



RUN apt-get update && apt-get install -y \ 
    postgresql-client \ 
    grep && rm -rf /var/lib/apt/lists/*
# Set directory
WORKDIR /app

# Install system dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Default command to run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

