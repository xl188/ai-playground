# ai-playground

AI 应用开发转型作品集仓库（Python/FastAPI 学习主线）。

> 目标：对标「AI 应用开发工程师」岗位（LLM 应用 / RAG / Agent / 内部效能工具）。

## 子项目

| 项目 | 说明 | 状态 |
|---|---|---|
| [llm-gateway](llm-gateway/) | OpenAI 兼容的多 Provider LLM 网关（FastAPI + Docker） | W0 ✅ / W1-4 进行中 |
| rag-qa | 文档问答（RAG，W5-8） | 规划中 |
| code-agent | 代码助手 Agent（W9-10） | 规划中 |

## llm-gateway 快速开始

```bash
cd llm-gateway
uv run pytest          # 跑测试
uv run uvicorn llm_gateway.main:app --reload   # 本地起服务
docker compose up -d --build                    # 容器化
```

详细文档见各子项目 README。
