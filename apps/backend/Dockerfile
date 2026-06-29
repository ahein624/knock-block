FROM python:3.13-slim AS runtime
WORKDIR /app
COPY pyproject.toml ./
RUN pip install --no-cache-dir uv && uv pip install --system -r pyproject.toml
COPY shared/python /app/shared/python
COPY apps/backend/src /app/apps/backend/src
ENV PYTHONPATH=/app/shared/python:/app/apps/backend/src
CMD ["uvicorn", "knockblock_backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
