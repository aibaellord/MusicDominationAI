"""
Consistent Hashing
Consistent hashing for load distribution.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import hashlib

logger = logging.getLogger(__name__)


class ConsistentHash:
    """
    Consistent Hashing for Load Distribution.
    
    Capabilities:
    - Consistent hashing ring
    - Virtual nodes for better distribution
    - Node addition/removal with minimal rehashing
    - Load balancing
    """
    
    def __init__(self, virtual_nodes: int = 150):
        """Initialize Consistent Hash"""
        self.virtual_nodes = virtual_nodes
        self.ring: Dict[int, str] = {}
        self.nodes: List[str] = []
        self.sorted_keys: List[int] = []
        
        logger.info(f"Consistent Hash initialized with {virtual_nodes} virtual nodes per node")
    
    def add_node(self, node: str):
        """Add a node to the ring"""
        if node in self.nodes:
            return
        
        self.nodes.append(node)
        
        # Add virtual nodes
        for i in range(self.virtual_nodes):
            key = self._hash(f"{node}:{i}")
            self.ring[key] = node
        
        # Sort keys for binary search
        self.sorted_keys = sorted(self.ring.keys())
    
    def remove_node(self, node: str):
        """Remove a node from the ring"""
        if node not in self.nodes:
            return
        
        self.nodes.remove(node)
        
        # Remove virtual nodes
        keys_to_remove = [
            key for key, value in self.ring.items()
            if value == node
        ]
        
        for key in keys_to_remove:
            del self.ring[key]
        
        self.sorted_keys = sorted(self.ring.keys())
    
    def get_node(self, key: str) -> Optional[str]:
        """Get node for a key"""
        if not self.sorted_keys:
            return None
        
        hash_key = self._hash(key)
        
        # Binary search for the first key >= hash_key
        for ring_key in self.sorted_keys:
            if ring_key >= hash_key:
                return self.ring[ring_key]
        
        # Wrap around to first node
        return self.ring[self.sorted_keys[0]]
    
    def _hash(self, key: str) -> int:
        """Hash a key"""
        return int(hashlib.md5(key.encode()).hexdigest(), 16)
    
    def get_distribution(self) -> Dict[str, int]:
        """Get distribution of keys across nodes"""
        distribution = {node: 0 for node in self.nodes}
        
        # Sample distribution
        for i in range(1000):
            test_key = f"key_{i}"
            node = self.get_node(test_key)
            if node:
                distribution[node] += 1
        
        return distribution

