"""
Performance Monitoring System
Monitors system performance and reports metrics.
"""

import time
import psutil
import logging
from typing import Dict, Optional
from datetime import datetime

logger = logging.getLogger(__name__)


class PerformanceMonitor:
    """System-wide performance monitoring."""
    
    def __init__(self):
        self.metrics = []
    
    def record_metric(
        self,
        operation: str,
        duration: float,
        cpu_usage: Optional[float] = None,
        ram_usage: Optional[float] = None,
        metadata: Optional[Dict] = None
    ):
        """Record performance metric."""
        metric = {
            "operation": operation,
            "duration_seconds": duration,
            "cpu_usage": cpu_usage or psutil.cpu_percent(),
            "ram_usage_mb": ram_usage or psutil.Process().memory_info().rss / (1024 ** 2),
            "timestamp": datetime.now().isoformat(),
            "metadata": metadata or {}
        }
        
        self.metrics.append(metric)
        logger.debug(f"Performance metric: {metric}")
    
    def get_metrics_summary(self) -> Dict:
        """Get summary of all metrics."""
        if not self.metrics:
            return {}
        
        operations = {}
        for metric in self.metrics:
            op = metric["operation"]
            if op not in operations:
                operations[op] = {
                    "count": 0,
                    "total_duration": 0.0,
                    "avg_duration": 0.0,
                    "max_duration": 0.0,
                    "min_duration": float('inf')
                }
            
            ops = operations[op]
            ops["count"] += 1
            ops["total_duration"] += metric["duration_seconds"]
            ops["max_duration"] = max(ops["max_duration"], metric["duration_seconds"])
            ops["min_duration"] = min(ops["min_duration"], metric["duration_seconds"])
        
        # Calculate averages
        for op in operations:
            ops = operations[op]
            ops["avg_duration"] = ops["total_duration"] / ops["count"]
            if ops["min_duration"] == float('inf'):
                ops["min_duration"] = 0.0
        
        return operations


# Global performance monitor
_performance_monitor = None


def get_performance_monitor() -> PerformanceMonitor:
    """Get global performance monitor instance."""
    global _performance_monitor
    if _performance_monitor is None:
        _performance_monitor = PerformanceMonitor()
    return _performance_monitor

