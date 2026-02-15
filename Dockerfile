FROM python:3.12-slim as base
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends gcc libpq-dev && rm -rf /var/lib/apt/lists/*
RUN pip install uv
COPY pyproject.toml .
RUN uv pip install --system -e .

FROM base as development
ENV ENVIRONMENT=development
COPY . .
EXPOSE 8000
CMD ["uvicorn", "src.speaker_service.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

FROM base as production
ENV ENVIRONMENT=production
COPY . .
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser
EXPOSE 8000
CMD ["uvicorn", "src.speaker_service.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
