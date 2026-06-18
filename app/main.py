import time
import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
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
from app.utils.response import error_response, success_response, ErrorCode

logger = logging.getLogger(__name__)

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


# Global exception handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Handle HTTPException with standardized response format"""
    # Map common status codes to error codes
    error_code_map = {
        400: ErrorCode.BAD_REQUEST,
        401: ErrorCode.UNAUTHORIZED,
        403: ErrorCode.FORBIDDEN,
        404: ErrorCode.NOT_FOUND,
        409: ErrorCode.CONFLICT,
        422: ErrorCode.VALIDATION_ERROR,
    }
    
    error_code = error_code_map.get(exc.status_code, ErrorCode.INTERNAL_ERROR)
    response_data = error_response(
        message=exc.detail,
        code=error_code,
        status_code=exc.status_code
    )
    
    return JSONResponse(
        status_code=exc.status_code,
        content=response_data,
        headers=exc.headers if exc.headers else None
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handle all unhandled exceptions with safe error message"""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    
    response_data = error_response(
        message="An internal server error occurred",
        code=ErrorCode.INTERNAL_ERROR,
        status_code=500
    )
    
    return JSONResponse(
        status_code=500,
        content=response_data
    )

# Development (More permissive)
if settings.ENVIRONMENT == "development":
    allow_methods = ["*"]
else:  # Production (Restricted)
    allow_methods=["GET", "POST", "PUT", "PATCH"]


# CORS MIDDLEWARE
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=allow_methods,
    allow_headers=["*"],
)

# Routers
app.include_router(api_route, prefix=settings.API_V1_STR)


@app.get("/", tags=["API System Controller"])
def root():
    return success_response(
        data={
            "project": settings.PROJECT_NAME,
            "version": settings.VERSION,
            "api": settings.API_V1_STR
        },
        message="welcome to api provider"
    )
