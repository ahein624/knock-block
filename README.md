# KnockBlock

KnockBlock is a web-managed LED matrix status platform for Raspberry Pi. It treats a display as a small canvas, keeps hardware access isolated in a renderer service, and exposes a polished web interface for scenes, scheduling, plugins, and operations.

The repository currently contains the Phase 1 foundation:

- FastAPI scene and display-control API
- independent Pillow renderer with emulator and hardware-driver boundary
- WebSocket event stream for live scene updates
- Next.js 16 dashboard and 64×32 matrix preview
- SQLite-first persistence through SQLAlchemy (PostgreSQL-compatible)
- Docker Compose development stack, tests, linting, and CI

## Quick start

Requirements: Docker with Compose, or Python 3.13+, `uv`, and Node.js 22+.

```bash
cp .env.example .env
docker compose up --build
```

Open the dashboard at <http://localhost:3000> and API documentation at <http://localhost:8000/docs>.

For local development without containers, see [docs/development.md](docs/development.md).

## Repository map

```text
apps/backend/    API, persistence, event distribution
apps/frontend/   Next.js web application
apps/renderer/   independent scene-to-pixels service
plugins/         first-party and local plugin packages (Phase 2)
shared/          cross-service contracts and primitives
docs/            architecture and contributor documentation
scripts/         installation and operations tooling
```

## Status

KnockBlock is pre-release software. The architectural contract is documented in [ADR 0001](docs/architecture/0001-service-boundaries.md) and the phased roadmap in [docs/roadmap.md](docs/roadmap.md).

## License

Apache-2.0. See [LICENSE](LICENSE).
