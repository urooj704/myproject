"""Configuration management for RAG Chatbot Backend.

Loads environment variables and validates required configuration.
"""
import os
from enum import Enum
from functools import lru_cache
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class EmbeddingProvider(str, Enum):
    """Supported embedding providers."""

    OPENAI = "openai"
    COHERE = "cohere"


class LLMProvider(str, Enum):
    """Supported LLM providers."""

    OPENAI = "openai"
    COHERE = "cohere"


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Embedding Provider Selection
    embedding_provider: EmbeddingProvider = Field(
        default=EmbeddingProvider.COHERE,
        description="Which embedding provider to use (openai or cohere)",
    )

    # OpenAI Configuration (optional if using Cohere)
    openai_api_key: Optional[str] = Field(
        default=None, description="OpenAI API key for embeddings and chat"
    )

    # Cohere Configuration (alternative to OpenAI)
    cohere_api_key: Optional[str] = Field(
        default=None, description="Cohere API key for embeddings"
    )

    # LLM Provider Selection
    llm_provider: LLMProvider = Field(
        default=LLMProvider.COHERE,
        description="Which LLM provider to use (openai or cohere)",
    )

    # OpenAI Configuration (optional if using Cohere)
    openai_api_key: Optional[str] = Field(
        default=None, description="OpenAI API key for embeddings"
    )

    # Cohere Configuration (alternative to OpenAI)
    cohere_api_key: Optional[str] = Field(
        default=None, description="Cohere API key for embeddings and LLM"
    )

    # LLM Configuration
    llm_model: str = Field(default="command-r-plus-08-2024", description="LLM chat model (gpt-4o or command-r-plus-08-2024)")

    # Qdrant Cloud Configuration
    qdrant_url: str = Field(..., description="Qdrant Cloud URL")
    qdrant_api_key: str = Field(..., description="Qdrant Cloud API key")

    # Neon Serverless Postgres Configuration
    neon_database_url: str = Field(
        ..., description="Neon Serverless Postgres connection URL"
    )

    # Application Configuration
    app_host: str = Field(default="0.0.0.0", description="Application host")
    app_port: int = Field(default=8000, description="Application port")
    debug: bool = Field(default=False, description="Debug mode")

    # RAG Configuration
    embedding_model: str = Field(
        default="embed-multilingual-v3.0", description="Embedding model name"
    )
    embedding_dimensions: int = Field(
        default=1024, description="Embedding dimensions (1024 for Cohere v3)"
    )
    relevance_threshold: float = Field(
        default=0.3, description="Minimum relevance score for retrieval"
    )
    max_chunks: int = Field(default=5, description="Maximum chunks to retrieve")

    model_config = SettingsConfigDict(
        env_prefix="",
        case_sensitive=False,
        env_file_encoding="utf-8",
        extra="ignore",
    )


def validate_environment() -> None:
    """Validate that all required environment variables are set.

    Raises:
        EnvironmentError: If any required environment variable is missing.
    """
    embedding_provider = os.getenv("EMBEDDING_PROVIDER", "cohere").lower()
    llm_provider = os.getenv("LLM_PROVIDER", "cohere").lower()

    required_vars = [
        "QDRANT_URL",
        "QDRANT_API_KEY",
        "NEON_DATABASE_URL",
    ]

    # Add embedding provider requirements
    if embedding_provider == "openai":
        required_vars.append("OPENAI_API_KEY")
    else:  # cohere
        required_vars.append("COHERE_API_KEY")

    # Add LLM provider requirements
    if llm_provider == "openai":
        # Need OpenAI API key for LLM
        if not os.getenv("OPENAI_API_KEY_FOR_LLM") and not os.getenv("OPENAI_API_KEY"):
            required_vars.append("OPENAI_API_KEY")
    else:  # cohere - uses same API key as embeddings
        pass  # COHERE_API_KEY already added above

    missing = [var for var in required_vars if not os.getenv(var)]
    if missing:
        raise EnvironmentError(
            f"Missing required environment variables: {', '.join(missing)}. "
            f"Please set them in your .env file or environment."
        )


@lru_cache()
def get_settings(env_file: str | None = None) -> Settings:
    """Get application settings (cached for performance).

    Args:
        env_file: Optional path to .env file. If not provided, looks for .env
                  in the backend directory.

    Returns:
        Settings: Application settings instance.
    """
    # Determine env file path
    if env_file is None:
        # Look for .env in the backend directory (where this file is located)
        backend_dir = Path(__file__).parent.parent
        env_file = str(backend_dir / ".env")

    # Load environment variables from .env file
    load_dotenv(env_file)

    # Load settings with env file
    settings = Settings(_env_file=env_file)
    validate_environment()
    return settings
