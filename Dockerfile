FROM python:3.11-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/app/.venv/bin:$PATH"

COPY app/requirements.txt app/requirements-dev.txt ./app/
RUN python -m venv .venv && \
    . .venv/bin/activate && \
    pip install --upgrade pip && \
    pip install -r app/requirements.txt

COPY app/src ./app/src

EXPOSE 8000

CMD ["uvicorn", "app.src.app:app", "--host", "0.0.0.0", "--port", "8000"]
