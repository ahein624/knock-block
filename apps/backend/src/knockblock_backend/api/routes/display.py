from uuid import UUID

import httpx
from fastapi import APIRouter, Depends, HTTPException
from knockblock_shared.scene import DisplayState, Scene
from sqlalchemy.ext.asyncio import AsyncSession

from ...config import Settings, get_settings
from ...database import get_session
from ...events import Event, broker
from ...models import SceneRecord

router = APIRouter(prefix="/display", tags=["display"])
_state = DisplayState()


@router.get("", response_model=DisplayState)
async def get_display() -> DisplayState:
    return _state


@router.post("/show", response_model=DisplayState)
async def show_scene(
    scene_id: UUID,
    session: AsyncSession = Depends(get_session),
    settings: Settings = Depends(get_settings),
) -> DisplayState:
    scene_record = await session.get(SceneRecord, scene_id)
    if scene_record is None:
        raise HTTPException(status_code=404, detail="Scene not found")
    scene = Scene.model_validate(scene_record)
    try:
        async with httpx.AsyncClient(timeout=2) as client:
            response = await client.post(f"{settings.renderer_url}/render", json=scene.model_dump(mode="json"))
            response.raise_for_status()
    except httpx.HTTPError as error:
        raise HTTPException(status_code=503, detail="Renderer unavailable") from error
    _state.active_scene = scene
    _state.connected = True
    await broker.publish(Event(type="display.changed", data=_state.model_dump(mode="json")))
    return _state
