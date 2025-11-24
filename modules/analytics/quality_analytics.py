"""
Quality Analytics and Reporting
Advanced analytics for quality metrics, trends, and insights.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple
import numpy as np
from datetime import datetime, timedelta
from collections import defaultdict
import matplotlib.pyplot as plt
from pathlib import Path


class QualityAnalytics:
    """
    Advanced quality analytics and reporting.
    """
    
    def __init__(self):
        self.quality_history = []
        self.trends = {}
    
    def analyze_quality_trends(
        self,
        metrics_history: List[Dict],
        window_size: int = 100,
    ) -> Dict:
        """
        Analyze quality trends over time.
        
        Args:
            metrics_history: History of quality metrics
            window_size: Window size for trend analysis
            
        Returns:
            Trend analysis results
        """
        if not metrics_history:
            return {}
        
        # Extract quality scores
        quality_scores = [
            m.get("quality_metrics", {}).get("quality_score", 0.0)
            for m in metrics_history
            if "quality_metrics" in m
        ]
        
        if not quality_scores:
            return {}
        
        # Calculate trends
        recent_scores = quality_scores[-window_size:]
        older_scores = quality_scores[:-window_size] if len(quality_scores) > window_size else []
        
        trends = {
            "current_avg": float(np.mean(recent_scores)),
            "historical_avg": float(np.mean(older_scores)) if older_scores else float(np.mean(recent_scores)),
            "trend": "improving" if (np.mean(recent_scores) > np.mean(older_scores)) else "stable" if older_scores else "new",
            "volatility": float(np.std(recent_scores)),
            "min_score": float(np.min(recent_scores)),
            "max_score": float(np.max(recent_scores)),
        }
        
        # Calculate improvement rate
        if older_scores:
            improvement = (np.mean(recent_scores) - np.mean(older_scores)) / np.mean(older_scores)
            trends["improvement_rate"] = float(improvement)
        else:
            trends["improvement_rate"] = 0.0
        
        return trends
    
    def generate_quality_report(
        self,
        metrics_history: List[Dict],
        output_path: Optional[str] = None,
    ) -> Dict:
        """
        Generate comprehensive quality report.
        
        Args:
            metrics_history: History of quality metrics
            output_path: Optional path to save report
            
        Returns:
            Quality report
        """
        # Analyze trends
        trends = self.analyze_quality_trends(metrics_history)
        
        # Extract all metrics
        all_quality_scores = [
            m.get("quality_metrics", {}).get("quality_score", 0.0)
            for m in metrics_history
            if "quality_metrics" in m
        ]
        
        all_phase_coherence = [
            m.get("quality_metrics", {}).get("phase_coherence", 0.0)
            for m in metrics_history
            if "quality_metrics" in m and "phase_coherence" in m.get("quality_metrics", {})
        ]
        
        all_info_preservation = [
            m.get("quality_metrics", {}).get("information_preservation", 0.0)
            for m in metrics_history
            if "quality_metrics" in m and "information_preservation" in m.get("quality_metrics", {})
        ]
        
        # Calculate statistics
        report = {
            "summary": {
                "total_processings": len(metrics_history),
                "avg_quality_score": float(np.mean(all_quality_scores)) if all_quality_scores else 0.0,
                "quality_guarantee_met": sum(1 for s in all_quality_scores if s >= 0.95) / len(all_quality_scores) if all_quality_scores else 0.0,
            },
            "phase_coherence": {
                "avg": float(np.mean(all_phase_coherence)) if all_phase_coherence else 0.0,
                "min": float(np.min(all_phase_coherence)) if all_phase_coherence else 0.0,
                "max": float(np.max(all_phase_coherence)) if all_phase_coherence else 0.0,
            },
            "information_preservation": {
                "avg": float(np.mean(all_info_preservation)) if all_info_preservation else 0.0,
                "min": float(np.min(all_info_preservation)) if all_info_preservation else 0.0,
                "max": float(np.max(all_info_preservation)) if all_info_preservation else 0.0,
            },
            "trends": trends,
            "distribution": {
                "quality_scores": {
                    "mean": float(np.mean(all_quality_scores)) if all_quality_scores else 0.0,
                    "std": float(np.std(all_quality_scores)) if all_quality_scores else 0.0,
                    "percentiles": {
                        "p25": float(np.percentile(all_quality_scores, 25)) if all_quality_scores else 0.0,
                        "p50": float(np.percentile(all_quality_scores, 50)) if all_quality_scores else 0.0,
                        "p75": float(np.percentile(all_quality_scores, 75)) if all_quality_scores else 0.0,
                        "p95": float(np.percentile(all_quality_scores, 95)) if all_quality_scores else 0.0,
                        "p99": float(np.percentile(all_quality_scores, 99)) if all_quality_scores else 0.0,
                    },
                },
            },
        }
        
        # Save report if path provided
        if output_path:
            import json
            with open(output_path, 'w') as f:
                json.dump(report, f, indent=2)
        
        return report
    
    def generate_quality_visualization(
        self,
        metrics_history: List[Dict],
        output_path: str,
    ):
        """
        Generate quality visualization charts.
        
        Args:
            metrics_history: History of quality metrics
            output_path: Path to save visualization
        """
        # Extract data
        quality_scores = [
            m.get("quality_metrics", {}).get("quality_score", 0.0)
            for m in metrics_history
            if "quality_metrics" in m
        ]
        
        if not quality_scores:
            return
        
        # Create figure
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))
        
        # Quality score over time
        axes[0, 0].plot(quality_scores)
        axes[0, 0].axhline(y=0.95, color='r', linestyle='--', label='Quality Guarantee (0.95)')
        axes[0, 0].set_title('Quality Score Over Time')
        axes[0, 0].set_xlabel('Processing #')
        axes[0, 0].set_ylabel('Quality Score')
        axes[0, 0].legend()
        axes[0, 0].grid(True)
        
        # Quality score distribution
        axes[0, 1].hist(quality_scores, bins=50, edgecolor='black')
        axes[0, 1].axvline(x=0.95, color='r', linestyle='--', label='Quality Guarantee')
        axes[0, 1].set_title('Quality Score Distribution')
        axes[0, 1].set_xlabel('Quality Score')
        axes[0, 1].set_ylabel('Frequency')
        axes[0, 1].legend()
        axes[0, 1].grid(True)
        
        # Moving average
        window = min(50, len(quality_scores) // 10)
        if window > 1:
            moving_avg = np.convolve(quality_scores, np.ones(window)/window, mode='valid')
            axes[1, 0].plot(moving_avg)
            axes[1, 0].axhline(y=0.95, color='r', linestyle='--', label='Quality Guarantee')
            axes[1, 0].set_title(f'Quality Score Moving Average (window={window})')
            axes[1, 0].set_xlabel('Processing #')
            axes[1, 0].set_ylabel('Moving Average Quality Score')
            axes[1, 0].legend()
            axes[1, 0].grid(True)
        
        # Quality guarantee compliance
        guarantee_met = [1 if s >= 0.95 else 0 for s in quality_scores]
        window = min(100, len(guarantee_met) // 5)
        if window > 1:
            compliance_rate = np.convolve(guarantee_met, np.ones(window)/window, mode='valid')
            axes[1, 1].plot(compliance_rate * 100)
            axes[1, 1].axhline(y=100, color='g', linestyle='--', label='100% Target')
            axes[1, 1].set_title('Quality Guarantee Compliance Rate')
            axes[1, 1].set_xlabel('Processing #')
            axes[1, 1].set_ylabel('Compliance Rate (%)')
            axes[1, 1].legend()
            axes[1, 1].grid(True)
        
        plt.tight_layout()
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()








