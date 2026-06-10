# Multi-stage build: install deps in a builder, copy into a slim runtime.
FROM python:3.12-slim AS builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim AS runtime

# Run as a non-root user.
RUN useradd --create-home --uid 10001 hermes
WORKDIR /app

COPY --from=builder /install /usr/local
COPY agent ./agent

USER hermes
EXPOSE 8080

# Single worker keeps the model's reasoning sequential per task; scale out with
# more ECS tasks rather than more workers per task.
CMD ["uvicorn", "agent.server:app", "--host", "0.0.0.0", "--port", "8080"]
