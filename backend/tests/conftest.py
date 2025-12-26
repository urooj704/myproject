"""Pytest configuration and fixtures."""
import asyncio
import os
from typing import AsyncGenerator, Generator
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
import pytest_asyncio

# Set test environment variables before imports
os.environ["OPENAI_API_KEY"] = "test-api-key"
os.environ["QDRANT_URL"] = "https://test.qdrant.cloud"
os.environ["QDRANT_API_KEY"] = "test-qdrant-key"
os.environ["NEON_DATABASE_URL"] = "postgres://test:test@ep-test.us-east-1.aws.neon.tech/main"


@pytest.fixture(scope="session")
def event_loop() -> Generator:
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def mock_embedding_service():
    """Mock embedding service for testing."""
    service = AsyncMock()
    service.embed_text.return_value = [0.1] * 1536
    service.embed_texts.return_value = [[0.1] * 1536]
    service.embed_query.return_value = [0.1] * 1536
    return service


@pytest.fixture
def mock_llm_service():
    """Mock LLM service for testing."""
    service = AsyncMock()
    service.generate_response.return_value = "Test response"
    service.generate_selection_response.return_value = "Test selection response"
    return service


@pytest.fixture
def mock_qdrant_service():
    """Mock Qdrant service for testing."""
    service = AsyncMock()
    service.health_check.return_value = {"status": "connected", "latency_ms": 10}
    service.search.return_value = [
        {
            "id": "test-id",
            "score": 0.85,
            "payload": {
                "module_name": "Module 1",
                "module_slug": "module-01",
                "chapter_name": "Chapter 1",
                "chapter_slug": "chapter-01",
                "source_path": "docs/modules/module-01/chapter-01.md",
                "content_hash": "abc123",
                "content_text": "Test content",
                "chunk_index": 0,
            },
        }
    ]
    return service


@pytest.fixture
def sample_chunks():
    """Sample chapter chunks for testing."""
    from src.models.entities import ChapterChunk

    return [
        ChapterChunk(
            module_name="Module 1: Python AI Integration with ROS 2",
            module_slug="module-01-python-ai-ros2",
            chapter_name="Introduction to ROS 2",
            chapter_slug="chapter-01-intro",
            source_path="docs/modules/module-01-python-ai-ros2/chapter-01-intro.md",
            content_hash="hash1",
            content_text="ROS 2 is the Robot Operating System version 2.",
            chunk_index=0,
        ),
        ChapterChunk(
            module_name="Module 1: Python AI Integration with ROS 2",
            module_slug="module-01-python-ai-ros2",
            chapter_name="Introduction to ROS 2",
            chapter_slug="chapter-01-intro",
            source_path="docs/modules/module-01-python-ai-ros2/chapter-01-intro.md",
            content_hash="hash2",
            content_text="It provides libraries and tools for robot software development.",
            chunk_index=1,
        ),
    ]


@pytest.fixture
def sample_chat_request():
    """Sample chat request payload."""
    return {"query": "What is ROS 2?", "max_chunks": 5}


@pytest.fixture
def sample_selection_request():
    """Sample selection chat request payload."""
    return {
        "selection": "ROS 2 is the Robot Operating System version 2 designed for production systems.",
        "query": "Explain this in simpler terms",
    }
