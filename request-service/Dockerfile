FROM python:3.12-slim

WORKDIR /app

ENV PYTHONPATH=/app \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY pytest.ini ./pytest.ini
COPY app ./app
# Behave, por padrão, procura a pasta /app/features.
# Esta cópia permite rodar simplesmente: behave
COPY app/features ./features

CMD uvicorn app.presentation.main:app --host 0.0.0.0 --port ${PORT:-8000}
