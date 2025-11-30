"""
Anomaly Detection
Behavioral anomaly detection for security.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
import numpy as np

logger = logging.getLogger(__name__)


class AnomalyDetector:
    """
    Behavioral Anomaly Detection System.
    
    Capabilities:
    - Real-time threat detection
    - Behavioral anomaly detection
    - Pattern recognition
    - Automatic threat response
    """
    
    def __init__(self):
        """Initialize Anomaly Detector"""
        self.baseline_metrics: Dict[str, List[float]] = {}
        self.anomalies: List[Dict[str, Any]] = []
        self.threshold_multiplier = 3.0  # 3 standard deviations
        
        logger.info("Anomaly Detector initialized")
    
    def update_baseline(self, metric_name: str, value: float):
        """Update baseline for metric"""
        if metric_name not in self.baseline_metrics:
            self.baseline_metrics[metric_name] = []
        
        self.baseline_metrics[metric_name].append(value)
        
        # Keep last 1000 values
        if len(self.baseline_metrics[metric_name]) > 1000:
            self.baseline_metrics[metric_name] = self.baseline_metrics[metric_name][-1000:]
    
    def detect_anomaly(self, metric_name: str, value: float) -> bool:
        """Detect anomaly in metric"""
        if metric_name not in self.baseline_metrics:
            return False
        
        baseline = self.baseline_metrics[metric_name]
        
        if len(baseline) < 10:
            return False  # Not enough data
        
        mean = np.mean(baseline)
        std = np.std(baseline)
        
        if std == 0:
            return False
        
        z_score = abs((value - mean) / std)
        
        if z_score > self.threshold_multiplier:
            anomaly = {
                "metric_name": metric_name,
                "value": value,
                "baseline_mean": mean,
                "baseline_std": std,
                "z_score": z_score,
                "detected_at": datetime.now()
            }
            
            self.anomalies.append(anomaly)
            logger.warning(f"Anomaly detected in {metric_name}: {value} (z-score: {z_score:.2f})")
            
            return True
        
        return False
    
    def get_recent_anomalies(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent anomalies"""
        return sorted(
            self.anomalies,
            key=lambda x: x["detected_at"],
            reverse=True
        )[:limit]

