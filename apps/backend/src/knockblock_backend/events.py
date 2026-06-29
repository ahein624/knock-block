import asyncio
from collections.abc import AsyncIterator

from pydantic import BaseModel


class Event(BaseModel):
    type: str
    data: dict[str, object]


class EventBroker:
    """In-process fan-out boundary; replaceable by Redis/NATS for clustered deployments."""

    def __init__(self) -> None:
        self._subscribers: set[asyncio.Queue[Event]] = set()

    async def publish(self, event: Event) -> None:
        for subscriber in self._subscribers.copy():
            await subscriber.put(event)

    async def subscribe(self) -> AsyncIterator[Event]:
        queue: asyncio.Queue[Event] = asyncio.Queue(maxsize=100)
        self._subscribers.add(queue)
        try:
            while True:
                yield await queue.get()
        finally:
            self._subscribers.discard(queue)


broker = EventBroker()
