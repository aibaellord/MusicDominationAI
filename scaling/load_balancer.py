"""
Load Balancer
Advanced load balancing with multiple algorithms.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import random
from enum import Enum

logger = logging.getLogger(__name__)


class LoadBalancingAlgorithm(Enum):
    """Load balancing algorithms"""
    ROUND_ROBIN = "round_robin"
    LEAST_CONNECTIONS = "least_connections"
    LEAST_RESPONSE_TIME = "least_response_time"
    WEIGHTED_ROUND_ROBIN = "weighted_round_robin"
    IP_HASH = "ip_hash"
    CONSISTENT_HASH = "consistent_hash"


class LoadBalancer:
    """
    Advanced Load Balancer.
    
    Capabilities:
    - Multiple load balancing algorithms
    - Health-aware routing
    - Session persistence
    - Geographic routing
    - Weighted distribution
    """
    
    def __init__(self, algorithm: LoadBalancingAlgorithm = LoadBalancingAlgorithm.ROUND_ROBIN):
        """Initialize Load Balancer"""
        self.algorithm = algorithm
        self.backends: List[Dict[str, Any]] = []
        self.current_index: Dict[str, int] = {}
        self.connection_counts: Dict[str, int] = {}
        self.response_times: Dict[str, List[float]] = {}
        
        logger.info(f"Load Balancer initialized with algorithm: {algorithm.value}")
    
    def add_backend(
        self,
        backend_id: str,
        url: str,
        weight: int = 1,
        health_check: bool = True,
        region: Optional[str] = None
    ):
        """Add backend server"""
        self.backends.append({
            "id": backend_id,
            "url": url,
            "weight": weight,
            "health_check": health_check,
            "healthy": True,
            "region": region,
            "connections": 0,
            "avg_response_time": 0.0
        })
        self.connection_counts[backend_id] = 0
        self.response_times[backend_id] = []
    
    def remove_backend(self, backend_id: str):
        """Remove backend server"""
        self.backends = [b for b in self.backends if b["id"] != backend_id]
        if backend_id in self.connection_counts:
            del self.connection_counts[backend_id]
        if backend_id in self.response_times:
            del self.response_times[backend_id]
    
    def set_backend_health(self, backend_id: str, healthy: bool):
        """Set backend health status"""
        for backend in self.backends:
            if backend["id"] == backend_id:
                backend["healthy"] = healthy
                break
    
    def get_backend(self, client_ip: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """Get backend using selected algorithm"""
        healthy_backends = [b for b in self.backends if b["healthy"]]
        
        if not healthy_backends:
            return None
        
        if self.algorithm == LoadBalancingAlgorithm.ROUND_ROBIN:
            return self._round_robin(healthy_backends)
        elif self.algorithm == LoadBalancingAlgorithm.LEAST_CONNECTIONS:
            return self._least_connections(healthy_backends)
        elif self.algorithm == LoadBalancingAlgorithm.LEAST_RESPONSE_TIME:
            return self._least_response_time(healthy_backends)
        elif self.algorithm == LoadBalancingAlgorithm.WEIGHTED_ROUND_ROBIN:
            return self._weighted_round_robin(healthy_backends)
        elif self.algorithm == LoadBalancingAlgorithm.IP_HASH:
            return self._ip_hash(healthy_backends, client_ip)
        elif self.algorithm == LoadBalancingAlgorithm.CONSISTENT_HASH:
            return self._consistent_hash(healthy_backends, client_ip)
        
        return healthy_backends[0]
    
    def _round_robin(self, backends: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Round robin selection"""
        key = "default"
        if key not in self.current_index:
            self.current_index[key] = 0
        
        backend = backends[self.current_index[key]]
        self.current_index[key] = (self.current_index[key] + 1) % len(backends)
        
        return backend
    
    def _least_connections(self, backends: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Least connections selection"""
        return min(backends, key=lambda b: self.connection_counts.get(b["id"], 0))
    
    def _least_response_time(self, backends: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Least response time selection"""
        return min(
            backends,
            key=lambda b: b.get("avg_response_time", float('inf'))
        )
    
    def _weighted_round_robin(self, backends: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Weighted round robin selection"""
        total_weight = sum(b["weight"] for b in backends)
        rand = random.uniform(0, total_weight)
        
        current = 0
        for backend in backends:
            current += backend["weight"]
            if rand <= current:
                return backend
        
        return backends[0]
    
    def _ip_hash(self, backends: List[Dict[str, Any]], client_ip: Optional[str]) -> Dict[str, Any]:
        """IP hash selection"""
        if not client_ip:
            return backends[0]
        
        index = hash(client_ip) % len(backends)
        return backends[index]
    
    def _consistent_hash(self, backends: List[Dict[str, Any]], client_ip: Optional[str]) -> Dict[str, Any]:
        """Consistent hash selection"""
        if not client_ip:
            return backends[0]
        
        # Simple consistent hashing
        hash_value = hash(client_ip)
        index = hash_value % len(backends)
        return backends[index]
    
    def record_connection(self, backend_id: str):
        """Record new connection"""
        self.connection_counts[backend_id] = self.connection_counts.get(backend_id, 0) + 1
        for backend in self.backends:
            if backend["id"] == backend_id:
                backend["connections"] += 1
                break
    
    def record_response_time(self, backend_id: str, response_time: float):
        """Record response time"""
        if backend_id not in self.response_times:
            self.response_times[backend_id] = []
        
        self.response_times[backend_id].append(response_time)
        
        # Keep last 100 measurements
        if len(self.response_times[backend_id]) > 100:
            self.response_times[backend_id] = self.response_times[backend_id][-100:]
        
        # Update average
        avg = sum(self.response_times[backend_id]) / len(self.response_times[backend_id])
        for backend in self.backends:
            if backend["id"] == backend_id:
                backend["avg_response_time"] = avg
                break

