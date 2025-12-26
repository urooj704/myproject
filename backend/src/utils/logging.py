"""Logging utilities for RAG Chatbot Backend.

Provides structured JSON logging for production environments.
"""
import json
import logging
import sys
from datetime import datetime
from typing import Any, Dict, Optional

import structlog


def setup_logging(debug: bool = False) -> None:
    """Configure structured JSON logging.

    Args:
        debug: Enable debug mode for more verbose output.
    """
    log_level = logging.DEBUG if debug else logging.INFO

    # Configure structlog
    structlog.configure(
        processors=[
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.filter_by_level,
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            structlog.processors.JSONRenderer(),
        ],
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )

    # Configure standard logging
    handler = logging.StreamHandler(sys.stdout)
    formatter = structlog.stdlib.ProcessorFormatter(
        processor=structlog.processors.JSONRenderer()
    )
    handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.handlers = [handler]
    root_logger.setLevel(log_level)


def get_logger(name: str) -> structlog.BoundLogger:
    """Get a logger with the given name.

    Args:
        name: Logger name (usually __name__).

    Returns:
        Configured logger instance.
    """
    return structlog.get_logger(name)


class RequestLogger:
    """Logger for HTTP request/response pairs."""

    def __init__(self, logger: structlog.BoundLogger):
        self.logger = logger

    def log_request(
        self,
        request_id: str,
        method: str,
        path: str,
        status_code: int,
        duration_ms: float,
        extra: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Log an HTTP request.

        Args:
            request_id: Unique identifier for the request.
            method: HTTP method.
            path: Request path.
            status_code: HTTP status code.
            duration_ms: Request duration in milliseconds.
            extra: Additional context to log.
        """
        log_data = {
            "event": "http_request",
            "request_id": request_id,
            "method": method,
            "path": path,
            "status_code": status_code,
            "duration_ms": duration_ms,
        }
        if extra:
            log_data.update(extra)

        if status_code >= 400:
            self.logger.error(**log_data)
        else:
            self.logger.info(**log_data)
