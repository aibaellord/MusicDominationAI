"""
Model Drift Detection
Monitors model performance and detects distribution shifts.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, Any, Optional, List
from collections import deque
import logging

logger = logging.getLogger(__name__)


class DriftDetector:
    """
    Detects distribution drift in model inputs/outputs.
    """
    
    def __init__(
        self,
        reference_stats: Optional[Dict[str, np.ndarray]] = None,
        window_size: int = 1000,
        threshold: float = 3.0,  # Z-score threshold
    ):
        """
        Args:
            reference_stats: Reference distribution statistics (mean, std) per feature
            window_size: Size of sliding window for recent statistics
            threshold: Z-score threshold for drift detection
        """
        self.reference_stats = reference_stats or {}
        self.window_size = window_size
        self.threshold = threshold
        self.recent_features: Dict[str, deque] = {}
        self.drift_alerts: List[Dict[str, Any]] = []
    
    def update_reference(self, features: Dict[str, np.ndarray]):
        """Update reference statistics from baseline data"""
        for key, values in features.items():
            if isinstance(values, np.ndarray):
                self.reference_stats[key] = {
                    "mean": np.mean(values),
                    "std": np.std(values) + 1e-8,
                }
    
    def add_observation(self, features: Dict[str, Any]) -> bool:
        """
        Add a new observation and check for drift.
        
        Returns:
            True if drift detected
        """
        drift_detected = False
        
        for key, value in features.items():
            if key not in self.reference_stats:
                continue
            
            # Convert to numpy array if needed
            if isinstance(value, (list, tuple)):
                value = np.array(value)
            elif not isinstance(value, np.ndarray):
                # Scalar value
                value = np.array([value])
            
            # Compute mean of current observation
            obs_mean = np.mean(value)
            
            # Get reference stats
            ref_mean = self.reference_stats[key]["mean"]
            ref_std = self.reference_stats[key]["std"]
            
            # Compute Z-score
            z_score = abs((obs_mean - ref_mean) / ref_std)
            
            # Check for drift
            if z_score > self.threshold:
                drift_detected = True
                alert = {
                    "feature": key,
                    "z_score": float(z_score),
                    "observed_mean": float(obs_mean),
                    "reference_mean": float(ref_mean),
                    "threshold": self.threshold,
                }
                self.drift_alerts.append(alert)
                logger.warning(f"Drift detected in {key}: Z-score {z_score:.2f} > {self.threshold}")
            
            # Update recent window
            if key not in self.recent_features:
                self.recent_features[key] = deque(maxlen=self.window_size)
            self.recent_features[key].append(obs_mean)
        
        return drift_detected
    
    def get_recent_stats(self) -> Dict[str, Dict[str, float]]:
        """Get statistics for recent window"""
        stats = {}
        for key, values in self.recent_features.items():
            if len(values) > 0:
                arr = np.array(list(values))
                stats[key] = {
                    "mean": float(np.mean(arr)),
                    "std": float(np.std(arr)),
                    "min": float(np.min(arr)),
                    "max": float(np.max(arr)),
                }
        return stats
    
    def get_drift_summary(self) -> Dict[str, Any]:
        """Get summary of drift detection"""
        return {
            "total_alerts": len(self.drift_alerts),
            "recent_alerts": self.drift_alerts[-10:] if self.drift_alerts else [],
            "recent_stats": self.get_recent_stats(),
        }


class PerformanceMonitor:
    """
    Monitors model performance metrics over time.
    """
    
    def __init__(self, window_size: int = 100):
        self.window_size = window_size
        self.metrics_history: Dict[str, deque] = {}
        self.performance_alerts: List[Dict[str, Any]] = []
    
    def log_metric(self, name: str, value: float, threshold: Optional[float] = None):
        """Log a performance metric"""
        if name not in self.metrics_history:
            self.metrics_history[name] = deque(maxlen=self.window_size)
        
        self.metrics_history[name].append(value)
        
        # Check threshold
        if threshold is not None and value < threshold:
            alert = {
                "metric": name,
                "value": value,
                "threshold": threshold,
            }
            self.performance_alerts.append(alert)
            logger.warning(f"Performance alert: {name} = {value:.4f} < {threshold:.4f}")
    
    def get_average(self, name: str) -> Optional[float]:
        """Get average of a metric over recent window"""
        if name not in self.metrics_history or len(self.metrics_history[name]) == 0:
            return None
        return float(np.mean(list(self.metrics_history[name])))
    
    def get_trend(self, name: str) -> Optional[float]:
        """Get trend (slope) of a metric"""
        if name not in self.metrics_history or len(self.metrics_history[name]) < 2:
            return None
        values = list(self.metrics_history[name])
        x = np.arange(len(values))
        slope = np.polyfit(x, values, 1)[0]
        return float(slope)

