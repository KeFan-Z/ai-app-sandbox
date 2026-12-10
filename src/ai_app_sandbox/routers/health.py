# src/ai_app_sandbox/routers/health.py

from fastapi import APIRouter

from ai_app_sandbox.services.greet import build_greeting

# 创建一个路由器
router = APIRouter()


@router.get("/health")
def health_check():
    """健康检查接口，确认服务还活着。"""
    return {"status": "ok"}


@router.get("/greet/{name}")
def greet_user(name: str):
    """接收名字，调用业务逻辑，返回结果。"""
    message = build_greeting(name)
    return {"message": message}
