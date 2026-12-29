# src/ai_app_sandbox/services/greet.py


def build_greeting(name: str, title: str | None = None) -> str:
    """一个纯业务逻辑函数，生成问候语。"""  # noqa: RUF002
    # 显式防御：如果是空字符串或全是空格，直接抛错  # noqa: RUF003
    if not name or not name.strip():
        raise ValueError("Name cannot be empty.")

    prefix = f"{title} " if title else ""
    return f"Hello, {prefix}{name}!"
