# src/ai_app_sandbox/services/greet.py

import structlog

logger = structlog.get_logger(__name__)


def build_greeting(name: str, title: str | None = None) -> str:
    if not name or not name.strip():
        raise ValueError("Name cannot be empty.")

    prefix = f"{title} " if title else ""
    message = f"Hello, {prefix}{name}!"
    logger.info("greeting_built", name=name, title=title, message=message)
    return message
