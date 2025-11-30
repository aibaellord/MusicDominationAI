"""
DDoS Protection
DDoS protection and mitigation.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta
from collections import defaultdict

logger = logging.getLogger(__name__)


class DDoSProtection:
    """
    DDoS Protection System.
    
    Capabilities:
    - DDoS detection
    - DDoS mitigation
    - Traffic filtering
    - Automatic blocking
    """
    
    def __init__(self):
        """Initialize DDoS Protection"""
        self.traffic_patterns: Dict[str, List[datetime]] = defaultdict(list)
        self.blocked_ips: List[str] = []
        self.ddos_threshold = 100  # requests per second
        
        logger.info("DDoS Protection initialized")
    
    def monitor_request(self, source_ip: str):
        """Monitor incoming request"""
        now = datetime.now()
        self.traffic_patterns[source_ip].append(now)
        
        # Keep only last minute
        cutoff = now - timedelta(minutes=1)
        self.traffic_patterns[source_ip] = [
            req_time for req_time in self.traffic_patterns[source_ip]
            if req_time >= cutoff
        ]
        
        # Check for DDoS
        request_count = len(self.traffic_patterns[source_ip])
        if request_count > self.ddos_threshold:
            self._mitigate_ddos(source_ip, request_count)
    
    def _mitigate_ddos(self, source_ip: str, request_count: int):
        """Mitigate DDoS attack"""
        if source_ip not in self.blocked_ips:
            self.blocked_ips.append(source_ip)
            logger.warning(
                f"DDoS attack detected from {source_ip}: "
                f"{request_count} requests/second (threshold: {self.ddos_threshold})"
            )
    
    def is_blocked(self, source_ip: str) -> bool:
        """Check if IP is blocked"""
        return source_ip in self.blocked_ips

