"""Observabilité : /health et /info (équivalent d'Actuator pour FastAPI)."""
from fastapi import APIRouter

router = APIRouter(tags=["Observability"])

SERVICE_NAME = "notification"
SERVICE_VERSION = "1.0.0"


@router.get("/health", summary="Santé du service", description="Lu par Eureka (health_check_url).")
def health() -> dict:
    return {"status": "UP"}


@router.get("/info", summary="Informations du service", description="Lien affiché dans le dashboard Eureka (status_page_url).")
def info() -> dict:
    return {"name": SERVICE_NAME, "version": SERVICE_VERSION}
