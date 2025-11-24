"""
Prometheus Metrics Integration
Expose metrics for monitoring and observability.
"""

from __future__ import annotations

from typing import Optional
import time
from functools import wraps

try:
    from prometheus_client import Counter, Histogram, Gauge, generate_latest, REGISTRY
    PROMETHEUS_AVAILABLE = True
except ImportError:
    PROMETHEUS_AVAILABLE = False

# Metrics
if PROMETHEUS_AVAILABLE:
    # Request metrics
    http_requests_total = Counter(
        'http_requests_total',
        'Total HTTP requests',
        ['method', 'endpoint', 'status']
    )
    
    http_request_duration = Histogram(
        'http_request_duration_seconds',
        'HTTP request duration',
        ['method', 'endpoint']
    )
    
    # Processing metrics
    processing_jobs_total = Counter(
        'processing_jobs_total',
        'Total processing jobs',
        ['job_type', 'status']
    )
    
    processing_duration = Histogram(
        'processing_duration_seconds',
        'Processing duration',
        ['job_type']
    )
    
    # Model metrics
    model_inference_total = Counter(
        'model_inference_total',
        'Total model inferences',
        ['model_name']
    )
    
    model_inference_latency = Histogram(
        'model_inference_latency_ms',
        'Model inference latency',
        ['model_name']
    )
    
    # Queue metrics
    celery_queue_length = Gauge(
        'celery_queue_length',
        'Celery queue length'
    )
    
    # System metrics
    active_connections = Gauge(
        'active_connections',
        'Active connections'
    )
else:
    # Stub metrics if Prometheus not available
    class StubMetric:
        def inc(self, *args, **kwargs): pass
        def observe(self, *args, **kwargs): pass
        def set(self, *args, **kwargs): pass
    
    http_requests_total = StubMetric()
    http_request_duration = StubMetric()
    processing_jobs_total = StubMetric()
    processing_duration = StubMetric()
    model_inference_total = StubMetric()
    model_inference_latency = StubMetric()
    celery_queue_length = StubMetric()
    active_connections = StubMetric()


def track_request_metrics(func):
    """Decorator to track request metrics"""
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start_time = time.time()
        try:
            response = await func(*args, **kwargs)
            status = "200"
            return response
        except Exception as e:
            status = "500"
            raise
        finally:
            duration = time.time() - start_time
            http_request_duration.observe(duration)
            # Note: method and endpoint would be extracted from request in production
    return wrapper


def get_metrics() -> str:
    """Get Prometheus metrics in text format"""
    if PROMETHEUS_AVAILABLE:
        return generate_latest(REGISTRY).decode('utf-8')
    return "# Prometheus not available\n"

