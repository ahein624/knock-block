from datetime import datetime
from enum import StrEnum
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field


class Theme(StrEnum):
    NEUTRAL = "neutral"
    INFO = "info"
    SUCCESS = "success"
    WARNING = "warning"
    DANGER = "danger"


class Animation(StrEnum):
    NONE = "none"
    PULSE = "pulse"
    SCROLL = "scroll"


class Scene(BaseModel):
    """Portable scene contract; deliberately independent from persistence and hardware."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID = Field(default_factory=uuid4)
    title: str = Field(min_length=1, max_length=64)
    subtitle: str | None = Field(default=None, max_length=128)
    icon: str | None = Field(default=None, max_length=64)
    theme: Theme = Theme.NEUTRAL
    animation: Animation = Animation.NONE
    duration_seconds: int | None = Field(default=None, ge=1, le=86_400)
    priority: int = Field(default=0, ge=-100, le=100)
    enabled: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class SceneCreate(BaseModel):
    title: str = Field(min_length=1, max_length=64)
    subtitle: str | None = Field(default=None, max_length=128)
    icon: str | None = Field(default=None, max_length=64)
    theme: Theme = Theme.NEUTRAL
    animation: Animation = Animation.NONE
    duration_seconds: int | None = Field(default=None, ge=1, le=86_400)
    priority: int = Field(default=0, ge=-100, le=100)


class DisplayState(BaseModel):
    active_scene: Scene | None = None
    connected: bool = False
    driver: str = "emulator"
    width: int = 64
    height: int = 32
