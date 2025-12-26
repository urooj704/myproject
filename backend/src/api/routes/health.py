"""Health check endpoint.

Reports backend and service health status.
"""
import logging
import time
from datetime import datetime
from typing import Dict

from fastapi import APIRouter, Depends

from src.db.postgres import PostgresDatabase, get_db
from src.models.schemas import HealthResponse, ServiceHealth
from src.services.qdrant import QdrantService, get_qdrant_service
from src.utils.errors import handle_exception

logger = logging.getLogger(__name__)

router = APIRouter(tags=["Health"])

# Track startup time for uptime calculation
start_time = time.time()


async def check_openai_health() -> ServiceHealth:
    """Check OpenAI API connectivity."""
    from src.services.embedding import get_embedding_service

    try:
        embedding_service = await get_embedding_service()
        start = time.perf_counter()
        await embedding_service.embed_text("health check")
        latency_ms = int((time.perf_counter() - start) * 1000)
        return ServiceHealth(status="connected", latency_ms=latency_ms)
    except Exception as e:
        logger.error(f"OpenAI health check failed: {e}")
        return ServiceHealth(status="error", error=str(e))


@router.get("/health", response_model=HealthResponse)
async def get_health(
    db: PostgresDatabase = Depends(get_db),
    qdrant: QdrantService = Depends(get_qdrant_service),
) -> HealthResponse:
    """Get the health status of the backend and all services.

    Returns:
        HealthResponse with overall status and individual service statuses.
    """
    try:
        # Check all services in parallel
        db_health = await db.health_check()
        qdrant_health = await qdrant.health_check()
        openai_health = await check_openai_health()

        # Determine overall status
        all_connected = all(
            s.get("status") == "connected"
            for s in [db_health, qdrant_health]
        ) and openai_health.status == "connected"

        services = {
            "qdrant": ServiceHealth(**qdrant_health),
            "neon": ServiceHealth(**db_health),
            "openai": openai_health,
        }

        overall_status = "healthy" if all_connected else "unhealthy"
        uptime_seconds = int(time.time() - start_time)

        return HealthResponse(
            status=overall_status,
            services=services,
            version="1.0.0",
            uptime_seconds=uptime_seconds,
        )

    except Exception as e:
        logger.error(f"Health check failed: {e}")
        error_response = handle_exception(e)
        return HealthResponse(
            status="unhealthy",
            services={},
            version="1.0.0",
        )
