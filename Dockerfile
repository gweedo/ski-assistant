FROM python:3.12-slim

WORKDIR /app

# Install system deps needed for asyncpg / bcrypt
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml alembic.ini ./
COPY src/ src/
RUN pip install --no-cache-dir -e .

CMD ["uvicorn", "ski_assistant.interface.main:app", "--host", "0.0.0.0", "--port", "8000"]
