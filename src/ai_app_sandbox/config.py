# src/ai_app_sandbox/config.py

import os

# 读取环境变量 APP_NAME，如果没有就默认叫 "AI App Sandbox"
APP_NAME = os.getenv("APP_NAME", "AI App Sandbox")
