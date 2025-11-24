"""
Advanced Metrics and Monitoring
Comprehensive monitoring for all maximum enhancement processing.
Real-time metrics, performance tracking, and quality analytics.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import numpy as np
from datetime import datetime, timedelta
from collections import defaultdict
import json
import time


class AdvancedMetricsCollector:
    """
    Collects comprehensive metrics for maximum quality processing.
    """
    
    def __init__(self):
        self.metrics_history = []
        self.performance_stats = defaultdict(list)
        self.quality_stats = defaultdict(list)
        self.error_log = []
        self.start_time = time.time()
    
    def record_processing(
        self,
        audio_length: float,
        processing_time: float,
        mode: str,
        quality_metrics: Dict,
        enhancement_report: Dict,
    ):
        """Record processing metrics."""
        metric = {
            "timestamp": datetime.now().isoformat(),
            "audio_length": audio_length,
            "processing_time": processing_time,
            "processing_speed": audio_length / processing_time if processing_time > 0 else 0,
            "mode": mode,
            "quality_metrics": quality_metrics,
            "enhancement_report": enhancement_report,
            "phases_applied": len(enhancement_report.get("phases", {})),
        }
        
        self.metrics_history.append(metric)
        
        # Update performance stats
        self.performance_stats["processing_times"].append(processing_time)
        self.performance_stats["processing_speeds"].append(metric["processing_speed"])
        
        # Update quality stats
        if "quality_score" in quality_metrics:
            self.quality_stats["quality_scores"].append(quality_metrics["quality_score"])
        if "phase_coherence" in quality_metrics:
            self.quality_stats["phase_coherence"].append(quality_metrics["phase_coherence"])
    
    def record_error(
        self,
        error_type: str,
        error_message: str,
        context: Optional[Dict] = None,
    ):
        """Record error for monitoring."""
        error_record = {
            "timestamp": datetime.now().isoformat(),
            "error_type": error_type,
            "error_message": error_message,
            "context": context or {},
        }
        self.error_log.append(error_record)
    
    def get_performance_summary(self) -> Dict:
        """Get performance summary statistics."""
        if not self.performance_stats["processing_times"]:
            return {}
        
        times = self.performance_stats["processing_times"]
        speeds = self.performance_stats["processing_speeds"]
        
        return {
            "total_processings": len(times),
            "avg_processing_time": float(np.mean(times)),
            "min_processing_time": float(np.min(times)),
            "max_processing_time": float(np.max(times)),
            "p95_processing_time": float(np.percentile(times, 95)),
            "p99_processing_time": float(np.percentile(times, 99)),
            "avg_processing_speed": float(np.mean(speeds)),
            "total_uptime_seconds": time.time() - self.start_time,
        }
    
    def get_quality_summary(self) -> Dict:
        """Get quality summary statistics."""
        if not self.quality_stats["quality_scores"]:
            return {}
        
        scores = self.quality_stats["quality_scores"]
        coherence = self.quality_stats.get("phase_coherence", [])
        
        summary = {
            "total_processings": len(scores),
            "avg_quality_score": float(np.mean(scores)),
            "min_quality_score": float(np.min(scores)),
            "max_quality_score": float(np.max(scores)),
            "quality_guarantee_met": sum(1 for s in scores if s >= 0.95) / len(scores) if scores else 0.0,
        }
        
        if coherence:
            summary["avg_phase_coherence"] = float(np.mean(coherence))
            summary["min_phase_coherence"] = float(np.min(coherence))
        
        return summary
    
    def get_error_summary(self) -> Dict:
        """Get error summary."""
        if not self.error_log:
            return {"total_errors": 0}
        
        error_types = defaultdict(int)
        for error in self.error_log:
            error_types[error["error_type"]] += 1
        
        return {
            "total_errors": len(self.error_log),
            "errors_by_type": dict(error_types),
            "error_rate": len(self.error_log) / max(1, len(self.metrics_history)),
        }
    
    def get_comprehensive_report(self) -> Dict:
        """Get comprehensive monitoring report."""
        return {
            "performance": self.get_performance_summary(),
            "quality": self.get_quality_summary(),
            "errors": self.get_error_summary(),
            "uptime_seconds": time.time() - self.start_time,
            "total_processings": len(self.metrics_history),
        }
    
    def export_metrics(self, filepath: str):
        """Export metrics to JSON file."""
        report = {
            "metrics_history": self.metrics_history,
            "summary": self.get_comprehensive_report(),
            "errors": self.error_log,
        }
        
        with open(filepath, 'w') as f:
            json.dump(report, f, indent=2)


class RealTimeMetricsDashboard:
    """
    Real-time metrics dashboard for monitoring.
    """
    
    def __init__(self, collector: AdvancedMetricsCollector):
        self.collector = collector
        self.update_interval = 1.0  # seconds
    
    def get_dashboard_data(self) -> Dict:
        """Get current dashboard data."""
        # Get recent metrics (last 100)
        recent_metrics = self.collector.metrics_history[-100:]
        
        # Calculate real-time stats
        if recent_metrics:
            recent_times = [m["processing_time"] for m in recent_metrics]
            recent_speeds = [m["processing_speed"] for m in recent_metrics]
            recent_quality = [
                m["quality_metrics"].get("quality_score", 0.0)
                for m in recent_metrics
                if "quality_score" in m["quality_metrics"]
            ]
        else:
            recent_times = []
            recent_speeds = []
            recent_quality = []
        
        return {
            "current_status": {
                "total_processings": len(self.collector.metrics_history),
                "recent_avg_time": float(np.mean(recent_times)) if recent_times else 0.0,
                "recent_avg_speed": float(np.mean(recent_speeds)) if recent_speeds else 0.0,
                "recent_avg_quality": float(np.mean(recent_quality)) if recent_quality else 0.0,
            },
            "performance": self.collector.get_performance_summary(),
            "quality": self.collector.get_quality_summary(),
            "errors": self.collector.get_error_summary(),
            "uptime": time.time() - self.collector.start_time,
        }








