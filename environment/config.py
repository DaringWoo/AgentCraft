from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from dotenv import find_dotenv, load_dotenv
from langchain_core.embeddings import Embeddings
from langchain_core.language_models.chat_models import BaseChatModel


def load_project_env(required: bool = False) -> Path | None:
    """Load the project .env file without overriding existing environment variables."""
    env_path = find_dotenv(filename=".env", usecwd=True)

    if not env_path:
        if required:
            raise FileNotFoundError(
                "未找到 .env 文件，请先复制 .env.example 并填写配置。"
            )
        return None

    load_dotenv(dotenv_path=env_path, override=False)
    return Path(env_path)


def get_required_env(name: str) -> str:
    """Read a required environment variable or raise a clear error."""
    value = os.getenv(name)

    if value is None or not value.strip():
        raise RuntimeError(f"缺少必需环境变量：{name}")

    return value.strip()


def get_optional_env(name: str, default: str | None = None) -> str | None:
    """Read an optional environment variable, treating blank values as absent."""
    value = os.getenv(name)

    if value is None or not value.strip():
        return default

    return value.strip()


@dataclass(frozen=True)
class ModelConfig:
    provider: str
    model: str
    api_key: str | None = field(default=None, repr=False)
    base_url: str | None = None
    temperature: float = 0.0
    timeout: float | None = None
    max_retries: int = 2
    use_responses_api: bool | None = None


def _get_float_env(name: str, default: float) -> float:
    value = os.getenv(name)
    return default if value in (None, "") else float(value)


def _get_int_env(name: str, default: int) -> int:
    value = os.getenv(name)
    return default if value in (None, "") else int(value)


OPENAI_COMPATIBLE_PROVIDERS = {
    "openai-compatible": ("OPENAI_COMPATIBLE", "OPENAI_COMPATIBLE_BASE_URL"),
    "bailian": ("BAILIAN", "BAILIAN_API_URL"),
    "deepseek": ("DEEPSEEK", "DEEPSEEK_API_URL"),
}


def get_model_config() -> ModelConfig:
    """Build model configuration from environment variables."""
    load_project_env()

    provider = os.getenv("MODEL_PROVIDER", "mock").strip().lower()

    if provider == "mock":
        return ModelConfig(
            provider=provider,
            model=os.getenv("MOCK_MODEL", "mock-chat-model"),
        )

    if provider == "openai":
        return ModelConfig(
            provider=provider,
            model=get_required_env("OPENAI_MODEL"),
            api_key=get_required_env("OPENAI_API_KEY"),
            base_url=get_optional_env("OPENAI_BASE_URL") or None,
            temperature=_get_float_env("OPENAI_TEMPERATURE", 0.0),
            timeout=_get_float_env("OPENAI_TIMEOUT", 30.0),
            max_retries=_get_int_env("OPENAI_MAX_RETRIES", 2),
        )

    if provider in OPENAI_COMPATIBLE_PROVIDERS:
        env_prefix, base_url_name = OPENAI_COMPATIBLE_PROVIDERS[provider]
        return ModelConfig(
            provider=provider,
            model=get_required_env(f"{env_prefix}_MODEL"),
            api_key=get_required_env(f"{env_prefix}_API_KEY"),
            base_url=get_required_env(base_url_name),
            temperature=_get_float_env("MODEL_TEMPERATURE", 0.0),
            timeout=_get_float_env("MODEL_TIMEOUT", 30.0),
            max_retries=_get_int_env("MODEL_MAX_RETRIES", 2),
            use_responses_api=False,
        )

    supported = "、".join(["mock", "openai", *OPENAI_COMPATIBLE_PROVIDERS])
    raise ValueError(f"不支持的 MODEL_PROVIDER：{provider!r}。当前支持：{supported}。")


def create_chat_model(config: ModelConfig | None = None) -> BaseChatModel:
    """Create a chat model without changing caller code when the provider changes."""
    config = config or get_model_config()

    if config.provider == "mock":
        from langchain_core.language_models.fake_chat_models import FakeListChatModel

        response = os.getenv(
            "MOCK_RESPONSE",
            "这是离线 Mock 模型的固定回答，用于验证程序结构。",
        )
        return FakeListChatModel(responses=[response], name=config.model)

    if config.provider == "openai" or config.provider in OPENAI_COMPATIBLE_PROVIDERS:
        from langchain_openai import ChatOpenAI

        kwargs: dict[str, Any] = {
            "model": config.model,
            "api_key": config.api_key,
            "temperature": config.temperature,
            "max_retries": config.max_retries,
        }
        if config.base_url:
            kwargs["base_url"] = config.base_url
        if config.timeout is not None:
            kwargs["timeout"] = config.timeout
        if config.use_responses_api is not None:
            kwargs["use_responses_api"] = config.use_responses_api

        return ChatOpenAI(**kwargs)

    raise ValueError(f"不支持的模型供应商：{config.provider!r}")


def create_embeddings() -> Embeddings:
    """Create an embeddings model from environment variables (default: bailian)."""
    load_project_env()

    provider = os.getenv("EMBEDDING_PROVIDER", "bailian").strip().lower()

    if provider == "bailian":
        from langchain_openai import OpenAIEmbeddings

        return OpenAIEmbeddings(
            model=os.getenv("BAILIAN_EMBEDDING_MODEL", "text-embedding-v3"),
            api_key=get_required_env("BAILIAN_API_KEY"),
            base_url=get_required_env("BAILIAN_API_URL"),
            # 部分私有化 MaaS 端点要求 input 为数组格式，不走 tiktoken 预分块
            check_embedding_ctx_length=False,
        )

    raise ValueError(f"不支持的 Embedding 供应商：{provider!r}。当前支持：bailian。")
