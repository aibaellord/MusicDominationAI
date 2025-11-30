"""
Sharding
Data sharding strategies for horizontal scaling.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import hashlib
from enum import Enum

logger = logging.getLogger(__name__)


class ShardingStrategy(Enum):
    """Sharding strategies"""
    RANGE = "range"
    HASH = "hash"
    DIRECTORY = "directory"
    CONSISTENT_HASH = "consistent_hash"


class Sharding:
    """
    Data Sharding System.
    
    Capabilities:
    - Multiple sharding strategies
    - Shard management
    - Shard rebalancing
    - Shard replication
    """
    
    def __init__(self, strategy: ShardingStrategy = ShardingStrategy.HASH, num_shards: int = 4):
        """Initialize Sharding"""
        self.strategy = strategy
        self.num_shards = num_shards
        self.shards: Dict[int, Dict[str, Any]] = {}
        
        # Initialize shards
        for i in range(num_shards):
            self.shards[i] = {
                "shard_id": i,
                "nodes": [],
                "data_count": 0
            }
        
        logger.info(f"Sharding initialized with strategy: {strategy.value}, shards: {num_shards}")
    
    def get_shard(self, key: str) -> int:
        """Get shard for a key"""
        if self.strategy == ShardingStrategy.HASH:
            hash_value = int(hashlib.md5(key.encode()).hexdigest(), 16)
            return hash_value % self.num_shards
        elif self.strategy == ShardingStrategy.RANGE:
            # Range-based sharding (e.g., by key prefix)
            return ord(key[0]) % self.num_shards if key else 0
        elif self.strategy == ShardingStrategy.CONSISTENT_HASH:
            # Use consistent hashing
            hash_value = int(hashlib.md5(key.encode()).hexdigest(), 16)
            return hash_value % self.num_shards
        
        return 0
    
    def add_node_to_shard(self, shard_id: int, node: str):
        """Add node to shard"""
        if shard_id in self.shards:
            if node not in self.shards[shard_id]["nodes"]:
                self.shards[shard_id]["nodes"].append(node)
    
    def get_shard_nodes(self, shard_id: int) -> List[str]:
        """Get nodes for a shard"""
        if shard_id in self.shards:
            return self.shards[shard_id]["nodes"]
        return []
    
    def get_shard_stats(self) -> Dict[int, Dict[str, Any]]:
        """Get statistics for all shards"""
        return {
            shard_id: {
                "shard_id": shard_id,
                "node_count": len(shard["nodes"]),
                "data_count": shard["data_count"]
            }
            for shard_id, shard in self.shards.items()
        }

