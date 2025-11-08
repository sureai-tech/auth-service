FROM python:3.11-slim

workdir ./app

# system deps for psycopg2
RUN apt-get update && apt-get install -y gcc libpq-dev build-essential --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

# Copy dependencies first (for better caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install watchdog for auto-reload
RUN pip install watchdog[watchmedo]

# Copy all code
COPY . .

# Expose app port
EXPOSE 8000

# Run FastAPI with auto-reload
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


