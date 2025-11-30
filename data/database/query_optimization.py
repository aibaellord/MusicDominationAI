"""
Query Optimization
Query optimization and performance tuning.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class QueryOptimizer:
    """
    Query Optimization System.
    
    Capabilities:
    - Query performance tuning
    - Query plan analysis
    - Index recommendations
    - Slow query detection
    """
    
    def __init__(self):
        """Initialize Query Optimizer"""
        self.query_history: List[Dict[str, Any]] = []
        self.slow_queries: List[Dict[str, Any]] = []
        self.slow_query_threshold = 1.0  # seconds
        
        logger.info("Query Optimizer initialized")
    
    def analyze_query(
        self,
        query: str,
        execution_time: float,
        rows_returned: int
    ) -> Dict[str, Any]:
        """Analyze query performance"""
        analysis = {
            "query": query,
            "execution_time": execution_time,
            "rows_returned": rows_returned,
            "timestamp": datetime.now(),
            "is_slow": execution_time > self.slow_query_threshold
        }
        
        self.query_history.append(analysis)
        
        if analysis["is_slow"]:
            self.slow_queries.append(analysis)
            logger.warning(f"Slow query detected: {execution_time:.2f}s")
        
        return analysis
    
    def get_optimization_recommendations(self, query: str) -> List[str]:
        """Get optimization recommendations for query"""
        recommendations = []
        
        # Check for missing indexes
        if "WHERE" in query.upper() and "INDEX" not in query.upper():
            recommendations.append("Consider adding index on WHERE clause columns")
        
        # Check for SELECT *
        if "SELECT *" in query.upper():
            recommendations.append("Avoid SELECT *, specify columns explicitly")
        
        # Check for missing LIMIT
        if "SELECT" in query.upper() and "LIMIT" not in query.upper():
            recommendations.append("Consider adding LIMIT clause for large result sets")
        
        return recommendations
    
    def get_slow_queries(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get slow queries"""
        return sorted(
            self.slow_queries,
            key=lambda x: x["execution_time"],
            reverse=True
        )[:limit]

