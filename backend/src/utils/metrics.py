"""Metrics utilities for RAG Chatbot Backend.

Provides request timing and performance metrics.
"""
import time
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import datetime
from typing import Callable, Generator


@dataclass
class RequestMetrics:
    """Metrics collected for a single request."""

    request_id: str
    endpoint: str
    method: str
    start_time: float
    end_time: float = field(default=0.0)
    status_code: int = 0
    error: str | None = None

    @property
    def duration_ms(self) -> float:
        """Calculate request duration in milliseconds."""
        return (self.end_time - self.start_time) * 1000

    def to_dict(self) -> dict:
        """Convert metrics to dictionary."""
        return {
            "request_id": self.request_id,
            "endpoint": self.endpoint,
            "method": self.method,
            "duration_ms": self.duration_ms,
            "status_code": self.status_code,
            "error": self.error,
            "timestamp": datetime.utcnow().isoformat(),
        }


class MetricsCollector:
    """Collects and reports metrics for the application."""

    def __init__(self):
        self.request_metrics: list[RequestMetrics] = []
        self.service_latencies: dict[str, list[float]] = {}
        self.request_counts: dict[str, int] = {}
        self.error_counts: dict[str, int] = {}

    def record_request(self, metrics: RequestMetrics) -> None:
        """Record metrics for a completed request."""
        self.request_metrics.append(metrics)
        key = f"{metrics.method} {metrics.endpoint}"
        self.request_counts[key] = self.request_counts.get(key, 0) + 1

        if metrics.error:
            self.error_counts[metrics.error] = self.error_counts.get(metrics.error, 0) + 1

    def record_service_latency(self, service: str, latency_ms: float) -> None:
        """Record latency for an external service call."""
        if service not in self.service_latencies:
            self.service_latencies[service] = []
        self.service_latencies[service].append(latency_ms)

    def get_summary(self) -> dict:
        """Get a summary of all collected metrics."""
        return {
            "total_requests": len(self.request_metrics),
            "request_counts": self.request_counts,
            "error_counts": self.error_counts,
            "service_latencies": {
                service: {
                    "count": len(latencies),
                    "avg_ms": sum(latencies) / len(latencies) if latencies else 0,
                    "max_ms": max(latencies) if latencies else 0,
                }
                for service, latencies in self.service_latencies.items()
            },
        }


# Global metrics collector instance
metrics_collector = MetricsCollector()


@contextmanager
def track_request(
    request_id: str, endpoint: str, method: str
) -> Generator[RequestMetrics, None, None]:
    """Context manager to track request metrics.

    Args:
        request_id: Unique identifier for the request.
        endpoint: API endpoint path.
        method: HTTP method.

    Yields:
        RequestMetrics object that can be updated with status and errors.
    """
    metrics = RequestMetrics(
        request_id=request_id,
        endpoint=endpoint,
        method=method,
        start_time=time.perf_counter(),
    )
    try:
        yield metrics
    except Exception as e:
        metrics.error = type(e).__name__
        raise
    finally:
        metrics.end_time = time.perf_counter()
        metrics_collector.record_request(metrics)


@contextmanager
def track_service_latency(service: str) -> Generator[None, None, None]:
    """Context manager to track external service latency.

    Args:
        service: Name of the external service.

    Yields:
        None
    """
    start = time.perf_counter()
    try:
        yield
    finally:
        duration_ms = (time.perf_counter() - start) * 1000
        metrics_collector.record_service_latency(service, duration_ms)


def timed_function(func: Callable) -> Callable:
    """Decorator to time function execution.

    Args:
        func: Function to time.

    Returns:
        Wrapped function that logs execution time.
    """

    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        duration_ms = (time.perf_counter() - start) * 1000
        # Could add logging here
        return result

    return wrapper
