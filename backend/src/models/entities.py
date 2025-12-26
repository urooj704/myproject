"""Domain entities for RAG Chatbot Backend.

Defines the core data structures used throughout the application.
"""
from datetime import datetime
from enum import Enum
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class IngestionStatus(str, Enum):
    """Status of an ingestion job."""

    STARTED = "started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


class ChatMode(str, Enum):
    """Mode of chat interaction."""

    GLOBAL = "global"
    SELECTION = "selection"


class ChapterChunk(BaseModel):
    """Represents an atomic unit of content from a Docusaurus chapter.

    This is the basic unit of retrieval for the RAG system.
    """

    id: UUID = Field(default_factory=uuid4, description="Unique identifier for the chunk")
    module_name: str = Field(..., description="Human-readable module title")
    module_slug: str = Field(..., description="URL-safe module identifier")
    chapter_name: str = Field(..., description="Human-readable chapter title")
    chapter_slug: str = Field(..., description="URL-safe chapter identifier")
    source_path: str = Field(..., description="Relative path to source markdown file")
    content_hash: str = Field(..., description="SHA-256 hash of chunk content for deduplication")
    content_text: str = Field(..., description="Actual text content of the chunk")
    chunk_index: int = Field(..., description="Position of chunk within chapter")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Ingestion timestamp")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="Last update timestamp")

    model_config = {
        "json_schema_extra": {
            "example": {
                "id": "550e8400-e29b-41d4-a716-446655440000",
                "module_name": "Module 1: Python AI Integration with ROS 2",
                "module_slug": "module-01-python-ai-ros2",
                "chapter_name": "Introduction to ROS 2 and the Robotic Nervous System",
                "chapter_slug": "chapter-01-intro-ros2-nervous-system",
                "source_path": "docs/modules/module-01-python-ai-ros2/chapter-01-intro-ros2-nervous-system.md",
                "content_hash": "abc123...",
                "content_text": "ROS 2 is the Robot Operating System version 2...",
                "chunk_index": 0,
            }
        }
    }


class VectorEmbedding(BaseModel):
    """Stores the vector representation of a ChapterChunk."""

    id: UUID = Field(default_factory=uuid4, description="Unique identifier")
    chunk_id: UUID = Field(..., description="Reference to ChapterChunk")
    embedding: list[float] = Field(..., description="OpenAI text-embedding-3-small output")
    dimensions: int = Field(default=1536, description="Embedding dimensions")
    model: str = Field(default="text-embedding-3-small", description="Embedding model name")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Creation timestamp")


class IngestionJob(BaseModel):
    """Tracks content ingestion runs for monitoring and debugging."""

    id: UUID = Field(default_factory=uuid4, description="Unique identifier")
    status: IngestionStatus = Field(
        default=IngestionStatus.STARTED, description="Job status"
    )
    files_processed: int = Field(default=0, description="Count of markdown files processed")
    chunks_created: int = Field(default=0, description="Count of chunks successfully created")
    embeddings_created: int = Field(default=0, description="Count of embeddings generated")
    errors: list[dict] = Field(default_factory=list, description="Array of error objects")
    started_at: datetime = Field(default_factory=datetime.utcnow, description="Job start timestamp")
    completed_at: Optional[datetime] = Field(None, description="Job completion timestamp")

    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization."""
        return {
            "id": str(self.id),
            "status": self.status.value,
            "files_processed": self.files_processed,
            "chunks_created": self.chunks_created,
            "embeddings_created": self.embeddings_created,
            "errors": self.errors,
            "started_at": self.started_at.isoformat(),
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
        }


class ChatSession(BaseModel):
    """Records chat interactions for debugging and improvement."""

    id: UUID = Field(default_factory=uuid4, description="Unique identifier")
    query: str = Field(..., description="User's original question")
    response: str = Field(..., description="Generated response")
    mode: ChatMode = Field(..., description="Chat mode (global or selection)")
    retrieved_chunks: int = Field(..., description="Number of chunks used for context")
    sources: list[dict] = Field(..., description="Array of source citations")
    latency_ms: int = Field(..., description="Processing time in milliseconds")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Session timestamp")

    def to_dict(self) -> dict:
        """Convert to dictionary for JSON serialization."""
        return {
            "id": str(self.id),
            "query": self.query,
            "response": self.response,
            "mode": self.mode.value,
            "retrieved_chunks": self.retrieved_chunks,
            "sources": self.sources,
            "latency_ms": self.latency_ms,
            "created_at": self.created_at.isoformat(),
        }


class RetrievedChunk(BaseModel):
    """A chunk retrieved from the vector database."""

    chunk: ChapterChunk
    relevance_score: float = Field(..., description="Cosine similarity score")

    model_config = {
        "json_schema_extra": {
            "example": {
                "chunk": {
                    "module_name": "Module 1",
                    "chapter_name": "Chapter 1",
                    "content_text": "...",
                },
                "relevance_score": 0.85,
            }
        }
    }


class SelectedTextQuery(BaseModel):
    """A query with user-provided selected text."""

    selection: str = Field(..., description="User-selected text from frontend")
    query: str = Field(..., description="User's question about the selection")
