import logging
from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_redoc_html, get_swagger_ui_html
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.session import get_db

from app.api import include_api_routers
from app.common.media import mount_uploads, router as media_router
from app.database.lifecycle import lifespan

logger = logging.getLogger(__name__)


def create_app(*, lifespan_handler=lifespan) -> FastAPI:
    """Build an independent HTTP application with replaceable dependencies/lifespan."""
    app = FastAPI(
        title="OneHealth Volunteer API",
        description="Secure volunteer registration and authentication APIs",
        version="1.0.0",
        lifespan=lifespan_handler,
    )


    def _make_json_safe(val):
        if hasattr(val, "filename"):
            return getattr(val, "filename", str(val))
        if isinstance(val, dict):
            return {k: _make_json_safe(v) for k, v in val.items()}
        if isinstance(val, (list, tuple, set)):
            return [_make_json_safe(v) for v in val]
        if isinstance(val, (str, int, float, bool, type(None))):
            return val
        return str(val)



    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        raw_errors = exc.errors()
        clean_errors = _make_json_safe(raw_errors)
        logger.warning("422 Validation Error on %s %s: %s", request.method, request.url.path, clean_errors)

        return JSONResponse(
            status_code=422,
            content={"detail": clean_errors},
        )


    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException):
        if exc.status_code == 422:
            print(f"!!! 422 HTTPException on {request.method} {request.url.path}: {exc.detail}", flush=True)
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail},
        )

    # The React web app (Vite) runs on a different origin in development, so it
    # needs CORS to call these APIs. Tighten / move to env before production.
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:8082",
            "http://127.0.0.1:8082",
    	"http://localhost:8080",

      
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/health")
    def health_check(db: Session = Depends(get_db)):
        db.execute(text("SELECT 1"))

        return {
            "status": "success",
            "application": "OneHealth Volunteer API",
            "database": "connected",
        }


    @app.get("/api", include_in_schema=False)
    @app.get("/api/", include_in_schema=False)
    def api_root():
        return {
            "status": "online",
            "name": "OneHealth Volunteer API",
            "docs": "/docs",
            "swagger": "/api/docs",
        }


    @app.get("/api/docs", include_in_schema=False)
    @app.get("/api/docs/", include_in_schema=False)
    @app.get("/api/swagger", include_in_schema=False)
    @app.get("/swagger", include_in_schema=False)
    @app.get("/api/documentation", include_in_schema=False)
    @app.get("/api/v1/docs", include_in_schema=False)
    async def swagger_ui_html():
        return get_swagger_ui_html(
            openapi_url="/api/openapi.json",
            title=f"{app.title} - Swagger UI",
            swagger_js_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js",
            swagger_css_url="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css",
        )


    @app.get("/api/openapi.json", include_in_schema=False)
    @app.get("/api/openapi", include_in_schema=False)
    @app.get("/api/schema", include_in_schema=False)
    async def openapi_json():
        return JSONResponse(app.openapi())


    @app.get("/api/redoc", include_in_schema=False)
    async def redoc_html():
        return get_redoc_html(
            openapi_url="/api/openapi.json",
            title=f"{app.title} - ReDoc",
        )


    include_api_routers(app)
    mount_uploads(app)
    app.include_router(media_router)

    return app


app = create_app()
