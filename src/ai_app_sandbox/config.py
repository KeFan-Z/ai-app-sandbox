# src/ai_app_sandbox/config.py

import os
from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=None,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_env: Literal["development", "staging", "production"] = "development"
    app_name: str = "AI App Sandbox"
    debug: bool = False
    secret_key: str = "dev-secret-key-change-me"


@lru_cache
def get_settings() -> Settings:
    env = os.getenv("APP_ENV", "development")
    return Settings(_env_file=f".env.{env}")
