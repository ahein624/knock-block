from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from knockblock_shared.scene import Scene, SceneCreate
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ...database import get_session
from ...events import Event, broker
from ...models import SceneRecord

router = APIRouter(prefix="/scenes", tags=["scenes"])


@router.get("", response_model=list[Scene])
async def list_scenes(session: AsyncSession = Depends(get_session)) -> list[SceneRecord]:
    result = await session.scalars(
        select(SceneRecord).order_by(SceneRecord.priority.desc(), SceneRecord.created_at.desc())
    )
    return list(result)


@router.post("", response_model=Scene, status_code=status.HTTP_201_CREATED)
async def create_scene(
    payload: SceneCreate, session: AsyncSession = Depends(get_session)
) -> SceneRecord:
    scene = SceneRecord(**payload.model_dump(mode="json"))
    session.add(scene)
    await session.commit()
    await session.refresh(scene)
    await broker.publish(Event(type="scene.created", data=Scene.model_validate(scene).model_dump(mode="json")))
    return scene


@router.get("/{scene_id}", response_model=Scene)
async def get_scene(scene_id: UUID, session: AsyncSession = Depends(get_session)) -> SceneRecord:
    scene = await session.get(SceneRecord, scene_id)
    if scene is None:
        raise HTTPException(status_code=404, detail="Scene not found")
    return scene
