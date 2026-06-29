# ADR 0001: Service boundaries and scene ownership

Status: accepted · 2026-06-28

## Context

KnockBlock must support development without Raspberry Pi hardware, survive web-process restarts, and grow from one local panel to multiple display types and hosts. Hardware libraries are platform-specific and can block timing-sensitive rendering loops.

## Decision

KnockBlock is split into three deployable services:

1. **Backend/control plane** owns durable configuration, scenes, schedules, plugin lifecycle, authentication, authorization, and the public API.
2. **Renderer/data plane** owns composition, animation timing, and display drivers. It accepts versioned scene documents and reports health/capabilities.
3. **Frontend** uses only the public backend API and event stream. Its preview implements the same scene contract but is not authoritative.

The canonical scene contract lives in `shared/`. API-to-renderer communication begins as HTTP because it is observable and easy to operate on one Pi. The boundary permits a durable queue or bidirectional protocol later without changing scene ownership.

SQLite is the default database; SQLAlchemy's async layer avoids SQLite-specific application queries and preserves PostgreSQL compatibility. Schema creation is temporary for Phase 1 and will be replaced by Alembic before the first stable release.

## Consequences

- Hardware failures cannot take down configuration and administration.
- Renderer and driver tests can run independently.
- Live events are currently process-local; multiple backend replicas will require Redis or NATS.
- Scene contracts need explicit versioning before third-party plugin support.
