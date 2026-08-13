# LLM Gateway 镜像（Docker Hub 基础镜像，走国内加速）
FROM python:3.12-slim

WORKDIR /app

# 运行时依赖（与 pyproject.toml 保持一致；走清华源加速）
RUN pip install --no-cache-dir -i https://pypi.tuna.tsinghua.edu.cn/simple \
    fastapi \
    "uvicorn[standard]" \
    pydantic-settings \
    httpx

# 业务代码
COPY src ./src

# 让 uvicorn 能 import src 下的包
ENV PYTHONPATH=/app/src

EXPOSE 8000

CMD ["uvicorn", "llm_gateway.main:app", "--host", "0.0.0.0", "--port", "8000"]
