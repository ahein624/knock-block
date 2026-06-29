# Roadmap

## Phase 1 — platform foundation

- [x] display driver abstraction and emulator
- [x] independent FastAPI backend and renderer
- [x] SQLite scene model and typed scene contract
- [x] browser matrix preview and WebSocket updates
- [ ] Alembic migrations and full scene editing
- [ ] production Raspberry Pi installation validation

## Phase 2 — product core

- plugin manifest, lifecycle, permissions, and subprocess isolation
- scheduler with recurrence, overrides, and trigger adapters
- optional local authentication and first-run setup
- versioned pixel icon library and media storage

## Phase 3 — connected experiences

- animation timeline and frame budgeting
- Home Assistant, Slack, GitHub, webhook, and Shortcut integrations
- audit log, delivery history, and failure recovery

## Phase 4 — ecosystem and scale

- community plugin SDK, signing, compatibility checks, and marketplace
- multiple displays, display groups, renderer enrollment, and cluster event bus

Every phase ships behind stable contracts and migrations; integrations do not receive unrestricted access to the host or database.
