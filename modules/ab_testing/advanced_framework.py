"""
Advanced A/B Testing Framework
Multi-variant testing with statistical analysis.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple
import numpy as np
from scipy import stats
from collections import defaultdict
from datetime import datetime


class AdvancedABTestingFramework:
    """
    Advanced A/B testing framework with statistical analysis.
    """
    
    def __init__(self):
        self.tests = {}
        self.results = defaultdict(list)
    
    def create_test(
        self,
        test_name: str,
        variants: List[str],
        metric: str = "quality_score",
    ) -> str:
        """
        Create A/B test.
        
        Args:
            test_name: Name of test
            variants: List of variant names
            metric: Metric to measure
            
        Returns:
            Test ID
        """
        test_id = f"{test_name}_{datetime.now().timestamp()}"
        
        self.tests[test_id] = {
            "name": test_name,
            "variants": variants,
            "metric": metric,
            "created": datetime.now().isoformat(),
            "results": {variant: [] for variant in variants},
        }
        
        return test_id
    
    def record_result(
        self,
        test_id: str,
        variant: str,
        value: float,
    ):
        """Record test result."""
        if test_id not in self.tests:
            raise ValueError(f"Test not found: {test_id}")
        
        if variant not in self.tests[test_id]["variants"]:
            raise ValueError(f"Invalid variant: {variant}")
        
        self.tests[test_id]["results"][variant].append(value)
    
    def analyze_test(
        self,
        test_id: str,
        confidence_level: float = 0.95,
    ) -> Dict:
        """
        Analyze A/B test results.
        
        Args:
            test_id: Test ID
            confidence_level: Confidence level (0.95 = 95%)
            
        Returns:
            Analysis results
        """
        if test_id not in self.tests:
            raise ValueError(f"Test not found: {test_id}")
        
        test = self.tests[test_id]
        variants = test["variants"]
        
        # Get results for each variant
        variant_results = {
            variant: test["results"][variant]
            for variant in variants
        }
        
        # Calculate statistics
        statistics = {}
        for variant, results in variant_results.items():
            if results:
                statistics[variant] = {
                    "mean": float(np.mean(results)),
                    "std": float(np.std(results)),
                    "count": len(results),
                    "sem": float(stats.sem(results)),  # Standard error of mean
                }
        
        # Statistical significance test
        if len(variants) >= 2 and all(len(variant_results[v]) > 0 for v in variants):
            # T-test between variants
            variant_names = list(variants)
            if len(variant_names) >= 2:
                group1 = variant_results[variant_names[0]]
                group2 = variant_results[variant_names[1]]
                
                if len(group1) > 1 and len(group2) > 1:
                    t_stat, p_value = stats.ttest_ind(group1, group2)
                    
                    is_significant = p_value < (1 - confidence_level)
                    
                    statistics["significance"] = {
                        "t_statistic": float(t_stat),
                        "p_value": float(p_value),
                        "is_significant": is_significant,
                        "confidence_level": confidence_level,
                    }
        
        # Determine winner
        winner = None
        if statistics:
            winner = max(
                statistics.items(),
                key=lambda x: x[1].get("mean", 0.0) if isinstance(x[1], dict) else 0.0
            )[0]
        
        return {
            "test_id": test_id,
            "statistics": statistics,
            "winner": winner,
            "total_samples": sum(len(variant_results[v]) for v in variants),
        }
    
    def get_confidence_intervals(
        self,
        test_id: str,
        confidence_level: float = 0.95,
    ) -> Dict:
        """Get confidence intervals for each variant."""
        if test_id not in self.tests:
            raise ValueError(f"Test not found: {test_id}")
        
        test = self.tests[test_id]
        intervals = {}
        
        for variant, results in test["results"].items():
            if len(results) > 1:
                mean = np.mean(results)
                sem = stats.sem(results)
                ci = stats.t.interval(
                    confidence_level,
                    len(results) - 1,
                    loc=mean,
                    scale=sem,
                )
                intervals[variant] = {
                    "mean": float(mean),
                    "confidence_interval": [float(ci[0]), float(ci[1])],
                    "confidence_level": confidence_level,
                }
        
        return intervals








