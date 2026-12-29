# src/ai_app_sandbox/config.py

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """应用配置：从环境变量和 .env 文件读取，带类型转换和校验。"""  # noqa: RUF002

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",  # 忽略 .env 中多出来的变量，避免升级时因多余字段报错  # noqa: RUF003
    )

    app_name: str = "AI App Sandbox"
    debug: bool = False
    secret_key: str = "dev-secret-key-change-me"  # 仅用于本地默认值，生产必须覆盖  # noqa: RUF003


@lru_cache
def get_settings() -> Settings:
    """整个应用生命周期内只初始化一次配置。"""
    return Settings()
