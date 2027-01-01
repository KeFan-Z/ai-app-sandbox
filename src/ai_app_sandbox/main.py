# src/ai_app_sandbox/main.py
# src/ai_app_sandbox/main.py

import time
import uuid

import structlog
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from ai_app_sandbox.config import get_settings
from ai_app_sandbox.logging_config import setup_logging
from ai_app_sandbox.routers import health
from ai_app_sandbox.routers import items as items_router
from ai_app_sandbox.services.greet import build_greeting

setup_logging()
logger = structlog.get_logger(__name__)

settings = get_settings()
app = FastAPI(title=settings.app_name)
app.include_router(items_router.router)


@app.middleware("http")
async def request_context_middleware(request: Request, call_next):
    """为每个请求绑定 request_id，记录访问日志，并写入响应头。"""
    structlog.contextvars.clear_contextvars()

    request_id = request.headers.get("X-Request-ID") or uuid.uuid4().hex
    structlog.contextvars.bind_contextvars(
        request_id=request_id,
        path=request.url.path,
        method=request.method,
    )

    start = time.perf_counter()
    try:
        response = await call_next(request)
        duration_ms = round((time.perf_counter() - start) * 1000, 2)
        response.headers["X-Request-ID"] = request_id
        logger.info(
            "request_completed",
            status_code=response.status_code,
            duration_ms=duration_ms,
        )
        return response
    except Exception:
        duration_ms = round((time.perf_counter() - start) * 1000, 2)
        logger.exception("request_failed", duration_ms=duration_ms)
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal Server Error"},
            headers={"X-Request-ID": request_id},
        )


@app.get("/greet")
def greet_endpoint(name: str, title: str | None = None):
    return {"message": build_greeting(name=name, title=title)}


app.include_router(health.router)
