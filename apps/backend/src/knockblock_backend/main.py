from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware

from .api.routes import display, scenes, system
from .config import get_settings
from .database import create_schema
from .events import broker


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    await create_schema()
    yield


app = FastAPI(
    title="KnockBlock API",
    version="0.1.0",
    description="Control plane for KnockBlock scenes, plugins, schedules, and displays.",
    lifespan=lifespan,
)
settings = get_settings()
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(scenes.router, prefix="/api")
app.include_router(display.router, prefix="/api")
app.include_router(system.router, prefix="/api")


@app.websocket("/api/ws")
async def websocket_events(websocket: WebSocket) -> None:
    await websocket.accept()
    try:
        async for event in broker.subscribe():
            await websocket.send_json(event.model_dump(mode="json"))
    except WebSocketDisconnect:
        return
