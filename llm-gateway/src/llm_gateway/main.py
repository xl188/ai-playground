"""LLM Gateway 入口（练手项目骨架）。

OpenAI 兼容的多 Provider LLM 网关 —— W0 阶段先跑通 hello world。
"""

from fastapi import FastAPI

app = FastAPI(
    title="LLM Gateway",
    version="0.1.0",
    description="OpenAI 兼容的多 Provider LLM 网关（W1-4 练手项目）",
)


@app.get("/")
def root() -> dict:
    return {"service": "llm-gateway", "status": "ok"}


@app.get("/health")
def health() -> dict:
    return {"status": "healthy"}
