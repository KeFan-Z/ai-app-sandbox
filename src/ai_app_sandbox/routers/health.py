# src/ai_app_sandbox/routers/health.py

import os
from typing import Annotated

from fastapi import APIRouter, Depends

from ai_app_sandbox.config import Settings, get_settings
from ai_app_sandbox.schemas import GreetRequest, GreetResponse
from ai_app_sandbox.services.greet import build_greeting

router = APIRouter()


@router.get("/health")
def health_check(settings: Annotated[Settings, Depends(get_settings)]):
    return {"status": "ok", "app_name": settings.app_name, "debug": settings.debug}


@router.post("/greet", response_model=GreetResponse)
def greet_user(request: GreetRequest):
    message = build_greeting(request.name, request.title)
    return {"message": message}
