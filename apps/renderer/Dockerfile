FROM python:3.13-slim AS runtime
WORKDIR /app
COPY pyproject.toml ./
RUN pip install --no-cache-dir uv && uv pip install --system -r pyproject.toml
COPY shared/python /app/shared/python
COPY apps/renderer/src /app/apps/renderer/src
ENV PYTHONPATH=/app/shared/python:/app/apps/renderer/src
CMD ["uvicorn", "knockblock_renderer.main:app", "--host", "0.0.0.0", "--port", "8001"]
