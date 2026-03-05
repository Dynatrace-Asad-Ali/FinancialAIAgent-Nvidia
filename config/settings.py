"""Configuration management for the Financial AI Agent."""
import os
from dataclasses import dataclass
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

@dataclass
class APIConfig:
    """API configuration settings."""
    nvidia_api_key: str
    nvidia_model_id: str
    tavily_api_key: str
    langchain_api_key: Optional[str] = None
    dynatrace_endpoint: Optional[str] = None
    dynatrace_token: Optional[str] = None


@dataclass
class AppConfig:
    """Application configuration settings."""
    timeout_seconds: int = 120
    recursion_limit: int = 100
    service_name: str = "FinancialAIAgent"

@dataclass()
class EmbeddingsConfig:
    """Configuration settings for vector embeddings"""
    embeddings_model_id: str


def load_config() -> tuple[APIConfig, AppConfig, EmbeddingsConfig]:
    """Load configuration from environment variables."""
    api_config = APIConfig(
      nvidia_api_key=os.environ.get("NVIDIA_API_KEY"),
      nvidia_model_id=os.environ.get("NVIDIA_MODEL_ID", "meta/llama-3.3-70b-instruct"),
      langchain_api_key=os.getenv("LANGCHAIN_API_KEY"),
      dynatrace_endpoint=os.getenv("DYNATRACE_EXPORTER_OTLP_ENDPOINT"),
      dynatrace_token=os.getenv("DYNATRACE_API_TOKEN"),
      tavily_api_key=os.getenv("TAVILY_API_KEY")
    )

    app_config = AppConfig(
        timeout_seconds=int(os.getenv("TIMEOUT_SECONDS", "120")),
        recursion_limit=int(os.getenv("RECURSION_LIMIT", "100")),
    )

    embeddings_config = EmbeddingsConfig(
        embeddings_model_id=os.environ.get("NVIDIA_EMBEDDING_MODEL_ID", "nvidia/llama-3.2-nv-embedqa-1b-v2")
    )
    return api_config, app_config, embeddings_config

def validate_config(api_config: APIConfig) -> list[str]:
    """Validate required configuration."""
    errors = []

    if not api_config.nvidia_api_key:
        errors.append("NVIDIA API Key is required")

    return errors
