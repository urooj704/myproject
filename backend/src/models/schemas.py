"""Pydantic schemas for API requests and responses.

Defines the data contract for all API endpoints.
"""
from datetime import datetime
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field, field_validator


class ChatRequest(BaseModel):
    """Request schema for global book mode chat."""

    query: str = Field(
        ...,
        min_length=3,
        max_length=2000,
        description="The user's question about the course content",
    )
    max_chunks: Optional[int] = Field(
        default=5,
        ge=1,
        le=10,
        description="Maximum number of context chunks to retrieve",
    )

    model_config = {
        "json_schema_extra": {
            "example": {"query": "What is ROS 2?", "max_chunks": 5}
        }
    }


class SelectionChatRequest(BaseModel):
    """Request schema for selection-constrained chat mode."""

    selection: str = Field(
        ...,
        min_length=10,
        max_length=8000,
        description="The text selected by the user in the frontend",
    )
    query: str = Field(
        ...,
        min_length=3,
        max_length=2000,
        description="The user's question about the selected text",
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "selection": "ROS 2 is the second generation of Robot Operating System...",
                "query": "Explain this in simpler terms",
            }
        }
    }


class Source(BaseModel):
    """Source citation for a chat response."""

    module: str = Field(..., description="Module name containing the source")
    chapter: str = Field(..., description="Chapter name containing the source")
    relevance_score: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Cosine similarity score of the retrieval",
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "module": "Module 1: Python AI Integration with ROS 2",
                "chapter": "Introduction to ROS 2 and the Robotic Nervous System",
                "relevance_score": 0.85,
            }
        }
    }


class ChatResponse(BaseModel):
    """Response schema for chat endpoints."""

    response: str = Field(..., description="The generated answer")
    sources: List[Source] = Field(
        default_factory=list, description="Citations for the retrieved content"
    )
    retrieved_chunks: int = Field(..., description="Number of chunks used for context")

    model_config = {
        "json_schema_extra": {
            "example": {
                "response": "ROS 2 (Robot Operating System 2) is the second generation...",
                "sources": [
                    {
                        "module": "Module 1: Python AI Integration with ROS 2",
                        "chapter": "Introduction to ROS 2 and the Robotic Nervous System",
                        "relevance_score": 0.85,
                    }
                ],
                "retrieved_chunks": 3,
            }
        }
    }


class ServiceHealth(BaseModel):
    """Health status of an individual service."""

    status: str = Field(..., description="Service status (connected, disconnected, error)")
    latency_ms: Optional[int] = Field(None, description="Last measured latency in milliseconds")
    error: Optional[str] = Field(None, description="Error message if status is not connected")

    model_config = {
        "json_schema_extra": {
            "example": {"status": "connected", "latency_ms": 45}
        }
    }


class HealthResponse(BaseModel):
    """Response schema for health check endpoint."""

    status: str = Field(..., description="Overall backend status")
    services: Dict[str, ServiceHealth] = Field(..., description="Status of individual services")
    version: str = Field(default="1.0.0", description="Backend version")
    uptime_seconds: Optional[int] = Field(None, description="Server uptime in seconds")

    model_config = {
        "json_schema_extra": {
            "example": {
                "status": "healthy",
                "services": {
                    "qdrant": {"status": "connected", "latency_ms": 45},
                    "neon": {"status": "connected", "latency_ms": 23},
                    "openai": {"status": "connected", "latency_ms": 120},
                },
                "version": "1.0.0",
                "uptime_seconds": 3600,
            }
        }
    }


class IngestionError(BaseModel):
    """Error encountered during content ingestion."""

    file: str = Field(..., description="Path to the file that failed")
    message: str = Field(..., description="Error message")
    line: Optional[int] = Field(None, description="Line number where error occurred")


class IngestionResponse(BaseModel):
    """Response schema for content ingestion endpoint."""

    status: str = Field(
        ...,
        description="Ingestion status (completed, failed, partial)",
    )
    files_processed: int = Field(..., description="Number of markdown files processed")
    chunks_created: int = Field(..., description="Number of content chunks created")
    embeddings_created: int = Field(..., description="Number of embeddings generated")
    duration_seconds: float = Field(..., description="Total ingestion time in seconds")
    errors: List[IngestionError] = Field(
        default_factory=list, description="Errors encountered during ingestion"
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "status": "completed",
                "files_processed": 12,
                "chunks_created": 48,
                "embeddings_created": 48,
                "duration_seconds": 45.5,
                "errors": [],
            }
        }
    }


class ErrorResponse(BaseModel):
    """Standard error response schema."""

    error: str = Field(..., description="Human-readable error message")
    code: str = Field(..., description="Machine-readable error code")
    details: Optional[Dict[str, Any]] = Field(None, description="Additional error details")

    model_config = {
        "json_schema_extra": {
            "example": {
                "error": "Service temporarily unavailable",
                "code": "SERVICE_UNAVAILABLE",
            }
        }
    }
