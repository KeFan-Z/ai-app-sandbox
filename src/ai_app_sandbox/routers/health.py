# src/ai_app_sandbox/routers/health.py

from fastapi import APIRouter

from ai_app_sandbox.schemas import GreetRequest, GreetResponse  # 引入刚才写的模型
from ai_app_sandbox.services.greet import build_greeting

# 创建一个路由器
router = APIRouter()


@router.get("/health")
def health_check():
    """健康检查接口，确认服务还活着。"""
    return {"status": "ok"}


# 注意这里改成了 post，并且使用了 response_model 强制约束输出
@router.post("/greet", response_model=GreetResponse)
def greet_user(request: GreetRequest):
    """接收 JSON 请求体，调用业务逻辑。"""
    # request 是一个 Pydantic 对象，通过 .name 拿到真实数据
    message = build_greeting(request.name, request.title)
    # 直接返回字典，FastAPI 会根据 response_model 自动校验并转为 JSON
    return {"message": message}
