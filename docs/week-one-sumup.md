# Week 1 Review & Job Target Analysis

## 一、灵魂三问

### 问题 1：uv 解决了什么 venv 解决不了的问题？

uv 不只是创建虚拟环境，它还通过 `uv.lock` 锁定跨平台的依赖版本，保证“我电脑上能跑，别人 clone 下来也能跑”。传统的 `venv + pip` 主要管理环境，不强制锁定完整依赖版本，而且安装速度较慢。uv 让依赖管理更可复现、更快，也更适合工程化项目。

### 问题 2：Pydantic 在 greet 接口里拦住了什么错误？

Pydantic 在请求进入业务代码之前就完成了数据校验，可以拦截字段缺失、类型错误、空字符串、超长字符串等问题，并返回清晰的 422 错误。这样业务代码不需要处理大量脏数据，后端逻辑更干净、更可靠。

### 问题 3：feature 分支合并时有没有冲突，怎么解的？

有。一次是因为远程 README 内容冲突，使用了 `git pull --allow-unrelated-histories` 合并远程历史；另一次是在添加 `title` 功能时创建了 feature 分支，体验了标准的分支开发、提交和 PR 合并流程。

## 二、本周最大收获

- 学会了用 uv 管理现代 Python 项目依赖和锁文件。
- 建立了清晰的 `src` 分层架构。
- 使用 Pydantic 做接口契约校验。
- 使用 pytest 编写自动化测试。
- 完成了 Git 分支、提交、推送和 PR 合并流程。
- 记录了 Linux 与 Windows 环境排错的真实问题。

## 三、本周最大卡点

- Windows 环境下命令行、路径或环境配置与 Linux 存在差异，排错成本较高。
- Git 远程仓库历史不一致导致合并时需要额外处理。
- 对工程化工具链还不熟练，需要继续通过项目巩固。

## 四、第 10 周投递靶子（第 1 周记录）

> 说明：以下为示例模板，请根据你在牛客/BOSS/拉勾看到的真实 JD 替换。

1. 要求熟悉 LangChain 框架，了解 Agent 开发。
2. 要求掌握 Docker 和 K8s 基础部署。
3. 要求了解向量数据库，如 Chroma、Milvus、Pinecone 的使用。
4. 要求熟悉异步编程，如 `async/await`。
5. 要求了解 RAG 基本流程和 Prompt 工程。
6. 要求具备 FastAPI / Python 后端开发经验。
7. 要求了解大模型微调或模型部署相关经验。

## 五、差距分析

目前已经具备：
- Python 基础项目结构
- uv 依赖管理
- FastAPI + Pydantic 基础接口开发
- pytest 测试
- Git 基本协作流程

后续需要补齐：
- Docker 容器化部署
- LangChain / Agent / RAG
- 向量数据库
- 异步编程
- 更完整的 README 和代码规范工具链

## 六、下周目标

- 完善 README 和 `.gitignore`
- 接入 Ruff + pre-commit
- 继续记录真实岗位要求，作为第 3-9 周学习靶子