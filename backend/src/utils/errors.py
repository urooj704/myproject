"""Custom exceptions for RAG Chatbot Backend.

Defines domain-specific exceptions with consistent error handling.
"""
from enum import Enum
from typing import Any, Dict, Optional


class ErrorCode(str, Enum):
    """Machine-readable error codes."""

    # Configuration errors
    MISSING_ENV_VAR = "MISSING_ENV_VAR"
    INVALID_CONFIG = "INVALID_CONFIG"

    # Service errors
    SERVICE_UNAVAILABLE = "SERVICE_UNAVAILABLE"
    SERVICE_TIMEOUT = "SERVICE_TIMEOUT"

    # Retrieval errors
    RETRIEVAL_FAILED = "RETRIEVAL_FAILED"
    NO_RELEVANT_CONTENT = "NO_RELEVANT_CONTENT"
    LOW_CONFIDENCE = "LOW_CONFIDENCE"

    # Ingestion errors
    INGESTION_FAILED = "INGESTION_FAILED"
    PARSE_ERROR = "PARSE_ERROR"
    EMBEDDING_FAILED = "EMBEDDING_FAILED"

    # Chat errors
    CHAT_FAILED = "CHAT_FAILED"
    INVALID_REQUEST = "INVALID_REQUEST"

    # Generic errors
    INTERNAL_ERROR = "INTERNAL_ERROR"
    NOT_FOUND = "NOT_FOUND"


class RAGChatbotError(Exception):
    """Base exception for RAG Chatbot errors."""

    def __init__(
        self,
        message: str,
        code: ErrorCode = ErrorCode.INTERNAL_ERROR,
        details: Optional[Dict[str, Any]] = None,
    ):
        self.message = message
        self.code = code
        self.details = details or {}
        super().__init__(self.message)


class ConfigurationError(RAGChatbotError):
    """Raised when configuration is invalid or missing."""

    def __init__(self, message: str, missing_vars: list[str] | None = None):
        details = {"missing_variables": missing_vars} if missing_vars else {}
        super().__init__(
            message=message,
            code=ErrorCode.MISSING_ENV_VAR,
            details=details,
        )


class ServiceUnavailableError(RAGChatbotError):
    """Raised when an external service is unavailable."""

    def __init__(self, service_name: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=f"{service_name} is unavailable",
            code=ErrorCode.SERVICE_UNAVAILABLE,
            details={"service": service_name, **(details or {})},
        )


class RetrievalError(RAGChatbotError):
    """Raised when content retrieval fails."""

    def __init__(
        self,
        message: str,
        code: ErrorCode = ErrorCode.RETRIEVAL_FAILED,
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message=message, code=code, details=details)


class NoRelevantContentError(RetrievalError):
    """Raised when no relevant content is found for a query."""

    def __init__(self, query: str):
        super().__init__(
            message="No relevant content found for the query",
            code=ErrorCode.NO_RELEVANT_CONTENT,
            details={"query": query},
        )


class IngestionError(RAGChatbotError):
    """Raised when content ingestion fails."""

    def __init__(self, message: str, file_path: str | None = None):
        details = {"file_path": file_path} if file_path else {}
        super().__init__(
            message=message,
            code=ErrorCode.INGESTION_FAILED,
            details=details,
        )


class ChatError(RAGChatbotError):
    """Raised when chat generation fails."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(
            message=message,
            code=ErrorCode.CHAT_FAILED,
            details=details,
        )


def handle_exception(error: Exception) -> Dict[str, Any]:
    """Convert an exception to a consistent error response.

    Args:
        error: The exception to handle.

    Returns:
        Dictionary with error code, message, and details.
    """
    if isinstance(error, RAGChatbotError):
        return {
            "error": error.message,
            "code": error.code.value,
            "details": error.details,
        }

    # Handle unexpected errors
    return {
        "error": "An unexpected error occurred",
        "code": ErrorCode.INTERNAL_ERROR.value,
        "details": {"type": type(error).__name__, "message": str(error)},
    }
