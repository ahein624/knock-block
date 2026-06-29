# Development

## Python services

```bash
uv sync --dev
PYTHONPATH=shared/python:apps/backend/src uv run uvicorn knockblock_backend.main:app --reload --port 8000
PYTHONPATH=shared/python:apps/renderer/src uv run uvicorn knockblock_renderer.main:app --reload --port 8001
```

The renderer defaults to the emulator and writes `runtime/previews/current.png`. Set `KNOCKBLOCK_DISPLAY_DRIVER=hub75` only on a configured Raspberry Pi with `rpi-rgb-led-matrix` bindings installed.

## Frontend

```bash
cd apps/frontend
npm install
npm run dev
```

## Verification

```bash
make test
make lint
```

Do not import `rgbmatrix` outside the HUB75 driver. This keeps development, CI, and non-Pi targets portable.
