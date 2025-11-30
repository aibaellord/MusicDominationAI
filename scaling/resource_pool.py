"""
Resource Pool
Resource pool management for efficient resource allocation.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import threading
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ResourceType(Enum):
    """Resource types"""
    CPU = "cpu"
    MEMORY = "memory"
    DISK = "disk"
    NETWORK = "network"
    GPU = "gpu"
    DATABASE_CONNECTION = "database_connection"


class ResourcePool:
    """
    Resource Pool Management System.
    
    Capabilities:
    - Resource pool management
    - Resource allocation and deallocation
    - Resource reservation
    - Resource borrowing
    - Pool statistics
    """
    
    def __init__(self):
        """Initialize Resource Pool"""
        self.pools: Dict[str, Dict[str, Any]] = {}
        self.allocations: Dict[str, Dict[str, Any]] = {}
        self.lock = threading.Lock()
        
        logger.info("Resource Pool initialized")
    
    def create_pool(
        self,
        pool_id: str,
        resource_type: ResourceType,
        total_capacity: float,
        max_allocation: Optional[float] = None
    ):
        """Create a resource pool"""
        with self.lock:
            self.pools[pool_id] = {
                "resource_type": resource_type.value,
                "total_capacity": total_capacity,
                "available_capacity": total_capacity,
                "max_allocation": max_allocation or total_capacity,
                "allocations": {},
                "created_at": datetime.now()
            }
    
    def allocate(
        self,
        pool_id: str,
        allocation_id: str,
        amount: float,
        priority: int = 0
    ) -> bool:
        """Allocate resources from pool"""
        with self.lock:
            if pool_id not in self.pools:
                return False
            
            pool = self.pools[pool_id]
            
            if pool["available_capacity"] < amount:
                return False
            
            if allocation_id in pool["allocations"]:
                return False  # Already allocated
            
            pool["available_capacity"] -= amount
            pool["allocations"][allocation_id] = {
                "amount": amount,
                "priority": priority,
                "allocated_at": datetime.now()
            }
            
            self.allocations[allocation_id] = {
                "pool_id": pool_id,
                "amount": amount
            }
            
            return True
    
    def deallocate(self, allocation_id: str) -> bool:
        """Deallocate resources"""
        with self.lock:
            if allocation_id not in self.allocations:
                return False
            
            allocation = self.allocations[allocation_id]
            pool_id = allocation["pool_id"]
            
            if pool_id in self.pools:
                pool = self.pools[pool_id]
                if allocation_id in pool["allocations"]:
                    amount = pool["allocations"][allocation_id]["amount"]
                    pool["available_capacity"] += amount
                    del pool["allocations"][allocation_id]
            
            del self.allocations[allocation_id]
            
            return True
    
    def get_pool_status(self, pool_id: str) -> Optional[Dict[str, Any]]:
        """Get pool status"""
        if pool_id not in self.pools:
            return None
        
        pool = self.pools[pool_id]
        
        return {
            "pool_id": pool_id,
            "resource_type": pool["resource_type"],
            "total_capacity": pool["total_capacity"],
            "available_capacity": pool["available_capacity"],
            "used_capacity": pool["total_capacity"] - pool["available_capacity"],
            "utilization": ((pool["total_capacity"] - pool["available_capacity"]) / pool["total_capacity"]) * 100,
            "active_allocations": len(pool["allocations"])
        }
    
    def get_all_pools_status(self) -> Dict[str, Dict[str, Any]]:
        """Get status of all pools"""
        return {
            pool_id: self.get_pool_status(pool_id)
            for pool_id in self.pools.keys()
        }

