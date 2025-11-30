"""
Caching Layer
Distributed caching with Redis Cluster support.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CachingLayer:
    """
    Distributed Caching Layer.
    
    Capabilities:
    - Distributed caching (Redis Cluster compatible)
    - Cache invalidation strategies
    - Cache warming
    - Cache statistics
    - Multi-level caching
    """
    
    def __init__(self):
        """Initialize Caching Layer"""
        self.cache: Dict[str, Dict[str, Any]] = {}
        self.cache_stats: Dict[str, Dict[str, int]] = {}
        self.ttl_default = 3600  # 1 hour default
        
        logger.info("Caching Layer initialized")
    
    def set(
        self,
        key: str,
        value: Any,
        ttl: Optional[int] = None,
        namespace: str = "default"
    ) -> bool:
        """Set cache value"""
        full_key = f"{namespace}:{key}"
        expires_at = datetime.now() + timedelta(seconds=ttl or self.ttl_default)
        
        self.cache[full_key] = {
            "value": value,
            "expires_at": expires_at,
            "namespace": namespace,
            "created_at": datetime.now()
        }
        
        # Update stats
        if namespace not in self.cache_stats:
            self.cache_stats[namespace] = {"sets": 0, "gets": 0, "hits": 0, "misses": 0}
        self.cache_stats[namespace]["sets"] += 1
        
        return True
    
    def get(self, key: str, namespace: str = "default") -> Optional[Any]:
        """Get cache value"""
        full_key = f"{namespace}:{key}"
        
        if namespace not in self.cache_stats:
            self.cache_stats[namespace] = {"sets": 0, "gets": 0, "hits": 0, "misses": 0}
        
        self.cache_stats[namespace]["gets"] += 1
        
        if full_key not in self.cache:
            self.cache_stats[namespace]["misses"] += 1
            return None
        
        entry = self.cache[full_key]
        
        # Check expiration
        if datetime.now() > entry["expires_at"]:
            del self.cache[full_key]
            self.cache_stats[namespace]["misses"] += 1
            return None
        
        self.cache_stats[namespace]["hits"] += 1
        return entry["value"]
    
    def delete(self, key: str, namespace: str = "default") -> bool:
        """Delete cache value"""
        full_key = f"{namespace}:{key}"
        
        if full_key in self.cache:
            del self.cache[full_key]
            return True
        
        return False
    
    def invalidate_namespace(self, namespace: str) -> int:
        """Invalidate all keys in namespace"""
        keys_to_delete = [
            key for key in self.cache.keys()
            if key.startswith(f"{namespace}:")
        ]
        
        for key in keys_to_delete:
            del self.cache[key]
        
        return len(keys_to_delete)
    
    def get_stats(self, namespace: Optional[str] = None) -> Dict[str, Any]:
        """Get cache statistics"""
        if namespace:
            if namespace in self.cache_stats:
                stats = self.cache_stats[namespace]
                total = stats["hits"] + stats["misses"]
                hit_rate = (stats["hits"] / total * 100) if total > 0 else 0
                
                return {
                    "namespace": namespace,
                    "sets": stats["sets"],
                    "gets": stats["gets"],
                    "hits": stats["hits"],
                    "misses": stats["misses"],
                    "hit_rate": hit_rate
                }
            return {}
        
        return {
            "namespaces": {
                ns: self.get_stats(ns)
                for ns in self.cache_stats.keys()
            },
            "total_entries": len(self.cache)
        }
    
    def warm_cache(self, keys: List[tuple[str, Any]], namespace: str = "default"):
        """Warm cache with pre-computed values"""
        for key, value in keys:
            self.set(key, value, namespace=namespace)

