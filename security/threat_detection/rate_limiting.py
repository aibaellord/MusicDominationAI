"""
Rate Limiting
Advanced rate limiting with adaptive thresholds.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta
from collections import defaultdict, deque

logger = logging.getLogger(__name__)


class RateLimiter:
    """
    Advanced Rate Limiting System.
    
    Capabilities:
    - Rate limiting with adaptive thresholds
    - Per-user rate limiting
    - Per-endpoint rate limiting
    - Sliding window algorithm
    """
    
    def __init__(self):
        """Initialize Rate Limiter"""
        self.rate_limits: Dict[str, Dict[str, int]] = {}
        self.request_counts: Dict[str, deque] = defaultdict(lambda: deque(maxlen=1000))
        
        logger.info("Rate Limiter initialized")
    
    def configure_limit(
        self,
        identifier: str,
        requests_per_minute: int,
        requests_per_hour: int = None
    ):
        """Configure rate limit"""
        self.rate_limits[identifier] = {
            "per_minute": requests_per_minute,
            "per_hour": requests_per_hour or requests_per_minute * 60
        }
    
    def check_rate_limit(
        self,
        identifier: str,
        default_per_minute: int = 60
    ) -> bool:
        """Check if request is within rate limit"""
        now = datetime.now()
        minute_ago = now - timedelta(minutes=1)
        hour_ago = now - timedelta(hours=1)
        
        limits = self.rate_limits.get(identifier, {
            "per_minute": default_per_minute,
            "per_hour": default_per_minute * 60
        })
        
        requests = self.request_counts[identifier]
        
        # Count requests in last minute
        recent_minute = sum(1 for req_time in requests if req_time >= minute_ago)
        
        # Count requests in last hour
        recent_hour = sum(1 for req_time in requests if req_time >= hour_ago)
        
        # Check limits
        if recent_minute >= limits["per_minute"]:
            logger.warning(f"Rate limit exceeded for {identifier}: {recent_minute}/{limits['per_minute']} per minute")
            return False
        
        if recent_hour >= limits["per_hour"]:
            logger.warning(f"Rate limit exceeded for {identifier}: {recent_hour}/{limits['per_hour']} per hour")
            return False
        
        # Record request
        requests.append(now)
        
        return True

