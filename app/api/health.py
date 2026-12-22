import redis
from fastapi import APIRouter, Response
from sqlalchemy import create_engine, text
from app.core.config import settings

router = APIRouter(tags=["health"])

# Global clients for dependency reuse
_engine = create_engine(settings.database_url, pool_pre_ping=True)
_redis_client = redis.Redis.from_url(settings.redis_url)


@router.get("/health")
def health() -> dict:
    """Liveness check: the API process is up."""
    return {"status": "ok"}


@router.get("/ready")
def ready(response: Response) -> dict:
    """Readiness check: dependencies (Postgres, Redis) are reachable."""
    checks = {}

    try:
        with _engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        checks["postgres"] = "ok"
    except Exception as exc:  # noqa: BLE001
        checks["postgres"] = f"error: {type(exc).__name__}"

    try:
        _redis_client.ping()
        checks["redis"] = "ok"
    except Exception as exc:  # noqa: BLE001
        checks["redis"] = f"error: {type(exc).__name__}"

    all_ok = all(v == "ok" for v in checks.values())
    if not all_ok:
        response.status_code = 503
    return {"status": "ready" if all_ok else "not_ready", "checks": checks}
