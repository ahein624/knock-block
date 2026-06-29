import os
from datetime import UTC, datetime
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from knockblock_shared.scene import Scene

from .drivers.base import DisplayDriver
from .drivers.emulator import EmulatorDriver
from .drivers.hub75 import Hub75Driver
from .engine import SceneRenderer

WIDTH = int(os.getenv("KNOCKBLOCK_DISPLAY_WIDTH", "64"))
HEIGHT = int(os.getenv("KNOCKBLOCK_DISPLAY_HEIGHT", "32"))
OUTPUT = Path(os.getenv("KNOCKBLOCK_PREVIEW_PATH", "runtime/previews/current.png"))


def build_driver() -> DisplayDriver:
    if os.getenv("KNOCKBLOCK_DISPLAY_DRIVER", "emulator") == "hub75":
        return Hub75Driver(WIDTH, HEIGHT)
    return EmulatorDriver(WIDTH, HEIGHT, OUTPUT)


driver = build_driver()
renderer = SceneRenderer(driver.width, driver.height)
app = FastAPI(title="KnockBlock Renderer", version="0.1.0")


@app.get("/health")
async def health() -> dict[str, object]:
    return {
        "status": "ok",
        "service": "renderer",
        "driver": type(driver).__name__,
        "dimensions": [driver.width, driver.height],
        "time": datetime.now(UTC).isoformat(),
    }


@app.post("/render")
async def render(scene: Scene) -> dict[str, object]:
    driver.show(renderer.render(scene))
    return {"rendered": True, "scene_id": str(scene.id), "width": driver.width, "height": driver.height}


@app.get("/preview.png", response_class=FileResponse)
async def preview() -> FileResponse:
    if not OUTPUT.exists():
        driver.show(renderer.render(Scene(title="KNOCKBLOCK", subtitle="READY", theme="info")))
    return FileResponse(OUTPUT, media_type="image/png", headers={"Cache-Control": "no-store"})
