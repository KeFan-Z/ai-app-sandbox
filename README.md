# ci和ruff的学习,规则了解

# ci在github被账户限制,目前跳过这个相关验证

# AI App Sandbox

一个用于练习 Python 工程化交付的最小 FastAPI 服务：从依赖锁定、分层架构、契约校验、测试、CI、容器化到结构化日志，完整走通一条可复现的工程链路。

## 为什么这样组织

这个项目不是“一个 FastAPI 示例”，而是一次工程化交付练习。核心判断是：**个人项目要能被面试官在 10 分钟内读懂，靠的不是功能多，而是每一个工程决策都有可追溯的痕迹。**

### 依赖与环境：为什么用 uv

- `uv.lock` 进入版本控制，CI 和 Docker 构建都使用 `uv sync --locked`，保证“我机器上能跑”不是交付标准。
- 代价：团队中不熟悉 uv 的成员需要一次学习成本；`uv.lock` 在多人协作时可能产生合并冲突，需要手动解决。

### 架构：为什么分层

- `src/ai_app_sandbox/services/greet.py` 中的 `build_greeting` 是纯函数，不依赖 FastAPI。HTTP 路由只负责契约和调用业务逻辑：`/health` 在 `routers/health.py`，`/greet` 当前直接定义在 `main.py`。
- 代价：对于当前只有两个端点的规模，分层是过度设计。但它的价值在于把“业务逻辑可以被非 HTTP 入口复用”固化进了结构，测试因此可以完全不启动服务器。

### 契约与测试：为什么先写防御再写测试

- `/greet` 通过 FastAPI 查询参数 `name` 和可选 `title` 接收输入；Service 层的 `build_greeting` 保留 `ValueError` 防御，防止非 HTTP 入口绕过 API 校验后静默返回错误结果。测试覆盖正常、空串、边界长度和 `title` 四条路径。
- 代价：防御性代码有少量重复；但对小项目来说，这比让错误输入悄悄变成 200 响应更安全。

### 交付：CI 和 Docker

- GitHub Actions 工作流运行 `ruff check`、`ruff format --check` 和 `pytest`；本地使用同样三条命令作为质量门禁。
- 多阶段 Dockerfile：builder 阶段用 `uv sync --locked --no-dev` 安装依赖，runtime 阶段只拷贝 `.venv` 和 `src/`，`uv` 二进制和构建缓存不进入最终镜像。
- 多环境配置通过 `APP_ENV` 选择 `.env.{env}`；`config.py` 使用 `pydantic-settings` 校验 `app_env` 和配置字段。

### 可观测性：结构化日志

- structlog 配置为开发彩色控制台、生产 JSON。中间件为每个请求绑定 `request_id` 并写入响应头 `X-Request-ID`，业务函数不需要手动传 `request_id`，`contextvars` 自动合并。
- 中间件在绑定前调用 `clear_contextvars()`，避免请求之间串号；异常请求也会记录 `request_failed` 并返回带 `X-Request-ID` 的 500 响应。

## 如果重做

- 会先写 `.dockerignore` 和 `README.md` 骨架，再开始写第一行业务代码。Day 1 的 commit 历史里，`README.md` 是最后补的；如果面试官翻最底部 commit，会看到这个顺序。
- `config.py` 在 Day 2 的版本使用了 `os.getenv`，Day 8 才升级为 `pydantic-settings`。如果重做，会在第一次写配置时就上 `BaseSettings`，避免一次迁移。
- 会把“本地质量门禁”和“CI 运行记录”在 README 里更早写清楚，而不是等到投递前补叙事。

## 快速运行

```bash
uv sync --locked
uv run uvicorn ai_app_sandbox.main:app --reload
uv run pytest -q
uv run ruff check .
uv run ruff format --check .
```

## 已知边界

- 没有真实用户和线上流量，所以“性能优化”和“故障复盘”的叙事不适用于这个项目。
- Docker 镜像没有推送到 registry，也没有在真实服务器上运行过；它的价值是证明多阶段构建和运行时配置注入的链路是通的。
- GitHub Actions 工作流已配置；当前账户的 Actions 额度可能受限，投递前以 GitHub 上最新实际运行状态为准，不以“配置了 CI”代替“CI 绿色”。
