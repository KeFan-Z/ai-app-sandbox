# tests/test_greet.py

import pytest

from ai_app_sandbox.services.greet import build_greeting


def test_build_greeting_normal():
    """测试正常姓名"""
    # Arrange & Act
    result = build_greeting("Alice")
    # Assert
    assert result == "Hello, Alice!"


def test_build_greeting_empty_raises_error():
    """测试空字符串，预期抛出 ValueError"""  # noqa: RUF002
    # 使用 pytest.raises 捕获异常
    with pytest.raises(ValueError, match="Name cannot be empty."):  # noqa: RUF043
        build_greeting("")

    # 顺便测一下全空格的情况
    with pytest.raises(ValueError):
        build_greeting("   ")


def test_build_greeting_boundary_length():
    """测试边界长度：很长很长的名字也不该崩溃"""  # noqa: RUF002
    long_name = "A" * 50
    result = build_greeting(long_name)
    assert result == f"Hello, {long_name}!"


# 在原有文件末尾加上这个用例
def test_build_greeting_with_title():
    """测试带头衔的问候"""
    result = build_greeting("Smith", title="Mr.")
    assert result == "Hello, Mr. Smith!"
