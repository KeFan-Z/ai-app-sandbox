# src/ai_app_sandbox/schemas.py

from datetime import datetime

from pydantic import BaseModel, Field


class GreetRequest(BaseModel):
    """请求体的契约：前端必须传一个 name 字段，长度 1-50"""

    name: str = Field(
        ...,  # ... 代表这是必填项
        min_length=1,
        max_length=50,
        description="要问候的人的名字",
    )
    # 新增 title 字段，可选，且只能用正则校验
    title: str | None = Field(default=None, pattern=r"^(Mr\.|Ms\.)$", description="头衔")


class GreetResponse(BaseModel):
    """响应体的契约：后端保证返回一个 message 字段"""

    message: str


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(None, max_length=500)
    price: float = Field(..., gt=0)


class ItemUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=100)
    description: str | None = Field(None, max_length=500)
    price: float | None = Field(None, gt=0)


class ItemRead(BaseModel):
    id: int
    name: str
    description: str | None
    price: float
    created_at: datetime
