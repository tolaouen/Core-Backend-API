import time

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import configure_mappers

from app.core.config import settings
from app.api.v1.api import api_route
from app.databases.db import (
    Base,
    engine,
    ensure_database_exists,
    ensure_default_roles,
    ensure_schema_compatibility,
)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc"
)

# create tables on startup, waiting for DB readiness
@app.on_event("startup")
def startup():
    ensure_database_exists()
    # Wait for DB to be ready before creating tables (docker-compose may start app before postgres is fully ready)
    for attempt in range(15):
        try:
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            break
        except OperationalError:
            if attempt == 14:
                raise
            time.sleep(2)

    Base.metadata.create_all(bind=engine)
    configure_mappers()
    ensure_schema_compatibility()
    ensure_default_roles()


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(api_route, prefix=settings.API_V1_STR)


@app.get("/", tags=["Health"])
def root():
    return {
        "message": f"Welcome to {settings.PROJECT_NAME}",
        "version": settings.VERSION,
        "api": settings.API_V1_STR
    }
