# src/ai_app_sandbox/services/greet.py
def build_greeting(name: str) -> str:
    """一个纯业务逻辑函数，生成问候语。"""
    if not name:
        return "Hello, stranger!"
    return f"Hello, {name}!"
