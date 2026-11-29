"""Notification microservice - entry point.

Run:  uvicorn app.main:app --reload --port 8084
  or: python -m app.main
"""
import logging
import os
from contextlib import asynccontextmanager

import py_eureka_client.eureka_client as eureka_client
from fastapi import FastAPI

from app.routers import health, notification

logger = logging.getLogger("notification")

# Port lu depuis une variable d'environnement (plusieurs instances possibles)
PORT = int(os.getenv("PORT", "8084"))
EUREKA_SERVER = os.getenv("EUREKA_SERVER", "http://localhost:8761/eureka")
# Mettre EUREKA_ENABLED=false pour lancer sans serveur Eureka
EUREKA_ENABLED = os.getenv("EUREKA_ENABLED", "true").lower() == "true"


@asynccontextmanager
async def lifespan(_app: FastAPI):
    # Démarrage : enregistrement dans Eureka
    if EUREKA_ENABLED:
        try:
            await eureka_client.init_async(
                eureka_server=EUREKA_SERVER,
                app_name="NOTIFICATION",
                instance_ip="127.0.0.1",
                instance_port=PORT,
                # URLs publiées dans Eureka : le lien de l'instance ouvre /info
                health_check_url=f"http://127.0.0.1:{PORT}/health",
                status_page_url=f"http://127.0.0.1:{PORT}/info",
            )
        except Exception as exc:  # le service reste utilisable sans Eureka
            logger.warning("Eureka registration failed: %s", exc)
    yield
    # Arrêt : désenregistrement
    if EUREKA_ENABLED:
        try:
            await eureka_client.stop_async()
        except Exception as exc:
            logger.warning("Eureka shutdown failed: %s", exc)


app = FastAPI(
    lifespan=lifespan,
    title="Notification Microservice API",
    version="1.0.0",
    description=(
        "Notification microservice (Python / FastAPI, no database). "
        "Only the hello endpoint is implemented; the notification logic is to be developed by students."
    ),
    contact={"name": "Badia Abouhdid"},
    servers=[{"url": f"http://localhost:{PORT}", "description": "Local"}],
    # Same URLs as the other microservices of the project
    docs_url="/swagger-ui",       # Swagger UI
    openapi_url="/v3/api-docs",   # OpenAPI JSON
    redoc_url="/redoc",           # alternative documentation
)

app.include_router(notification.router)
app.include_router(health.router)

# TODO (students): if you add other routers, include them here.


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=PORT, reload=True)
