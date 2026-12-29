# src/ai_app_sandbox/main.py

from fastapi import FastAPI

from ai_app_sandbox.config import get_settings
from ai_app_sandbox.routers import health

settings = get_settings()

app = FastAPI(title=settings.app_name)

app.include_router(health.router)
