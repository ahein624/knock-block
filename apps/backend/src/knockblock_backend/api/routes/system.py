from datetime import UTC, datetime

from fastapi import APIRouter

router = APIRouter(prefix="/system", tags=["system"])


@router.get("")
async def system_status() -> dict[str, object]:
    return {"status": "ok", "service": "backend", "time": datetime.now(UTC).isoformat()}
