"""Health check endpoint router."""

from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/health", summary="Health Check", description="Returns service health status.")
def get_health():
    """Health check endpoint.

    Returns:
        JSON object containing service health status.
    """
    return {"status": "healthy", "service": "map-coloring-ai"}
