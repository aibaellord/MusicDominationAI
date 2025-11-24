"""
Monitoring Middleware
Middleware for API monitoring and metrics collection.
"""

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
import time
from typing import Callable

from modules.monitoring.advanced_metrics import AdvancedMetricsCollector


class MonitoringMiddleware(BaseHTTPMiddleware):
    """
    Middleware for monitoring API requests.
    """
    
    def __init__(self, app, metrics_collector: AdvancedMetricsCollector):
        super().__init__(app)
        self.metrics = metrics_collector
    
    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """Process request and collect metrics."""
        start_time = time.time()
        
        # Process request
        response = await call_next(request)
        
        # Calculate metrics
        processing_time = time.time() - start_time
        
        # Record metrics
        self.metrics.record_processing(
            audio_length=0,  # Will be updated if audio processing occurred
            processing_time=processing_time,
            mode="api",
            quality_metrics={},
            enhancement_report={
                "endpoint": str(request.url.path),
                "method": request.method,
                "status_code": response.status_code,
            },
        )
        
        # Add headers
        response.headers["X-Processing-Time"] = str(processing_time)
        
        return response








