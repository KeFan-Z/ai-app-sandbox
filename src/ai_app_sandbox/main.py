# src/ai_app_sandbox/main.py

from fastapi import FastAPI

from ai_app_sandbox.config import APP_NAME
from ai_app_sandbox.routers import health

# 创建 FastAPI 实例
app = FastAPI(title=APP_NAME)

# 挂载路由
app.include_router(health.router)
