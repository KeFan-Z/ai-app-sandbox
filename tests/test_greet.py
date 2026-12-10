# tests/test_greet.py

from ai_app_sandbox.services.greet import build_greeting


def test_build_greeting():
    assert build_greeting("World") == "Hello, World!"
    assert build_greeting("") == "Hello, stranger!"
