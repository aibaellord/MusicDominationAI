"""
Intelligent Caching System
Smart caching for all 9 components and analysis results.
"""

from __future__ import annotations

import hashlib
import json
import pickle
from typing import Dict, Any, Optional
from datetime import datetime, timedelta
import logging

try:
    import redis
    REDIS_AVAILABLE = True
except ImportError:
    REDIS_AVAILABLE = False
    redis = None

logger = logging.getLogger(__name__)


class IntelligentCache:
    """
    Intelligent caching system for audio processing results.
    """
    
    def __init__(self, use_redis: bool = True, ttl_seconds: int = 3600):
        self.use_redis = use_redis and REDIS_AVAILABLE
        self.ttl_seconds = ttl_seconds
        
        if self.use_redis:
            try:
                self.redis_client = redis.Redis(host='localhost', port=6379, db=0)
                self.redis_client.ping()
                logger.info("Redis cache initialized")
            except Exception as e:
                logger.warning(f"Redis unavailable, using in-memory cache: {e}")
                self.use_redis = False
                self.memory_cache: Dict[str, Dict[str, Any]] = {}
        else:
            self.memory_cache: Dict[str, Dict[str, Any]] = {}
            logger.info("Using in-memory cache")
    
    def _generate_key(
        self,
        audio_hash: str,
        component: str,
        params: Dict[str, Any],
    ) -> str:
        """Generates cache key."""
        params_str = json.dumps(params, sort_keys=True)
        key_data = f"{component}:{audio_hash}:{params_str}"
        return hashlib.sha256(key_data.encode()).hexdigest()
    
    def _hash_audio(self, audio: Any) -> str:
        """Hashes audio for cache key."""
        # Use audio metadata for hashing (shape, dtype, sample rate)
        if isinstance(audio, dict):
            audio_data = json.dumps(audio, sort_keys=True)
        else:
            # For numpy arrays, use shape and dtype
            audio_data = f"{audio.shape}:{audio.dtype}"
        
        return hashlib.sha256(audio_data.encode()).hexdigest()
    
    def get(
        self,
        audio: Any,
        component: str,
        params: Dict[str, Any],
    ) -> Optional[Any]:
        """
        Gets cached result.
        
        Args:
            audio: Input audio (for hashing)
            component: Component name
            params: Processing parameters
            
        Returns:
            Cached result or None
        """
        audio_hash = self._hash_audio(audio)
        key = self._generate_key(audio_hash, component, params)
        
        if self.use_redis:
            try:
                cached = self.redis_client.get(key)
                if cached:
                    return pickle.loads(cached)
            except Exception as e:
                logger.warning(f"Redis get failed: {e}")
        else:
            if key in self.memory_cache:
                entry = self.memory_cache[key]
                # Check expiration
                if datetime.now() < entry['expires']:
                    return entry['data']
                else:
                    del self.memory_cache[key]
        
        return None
    
    def set(
        self,
        audio: Any,
        component: str,
        params: Dict[str, Any],
        result: Any,
    ) -> None:
        """
        Sets cached result.
        
        Args:
            audio: Input audio (for hashing)
            component: Component name
            params: Processing parameters
            result: Result to cache
        """
        audio_hash = self._hash_audio(audio)
        key = self._generate_key(audio_hash, component, params)
        
        if self.use_redis:
            try:
                serialized = pickle.dumps(result)
                self.redis_client.setex(key, self.ttl_seconds, serialized)
            except Exception as e:
                logger.warning(f"Redis set failed: {e}")
        else:
            expires = datetime.now() + timedelta(seconds=self.ttl_seconds)
            self.memory_cache[key] = {
                'data': result,
                'expires': expires,
            }
    
    def invalidate(self, component: Optional[str] = None) -> None:
        """
        Invalidates cache.
        
        Args:
            component: Component name (None = all)
        """
        if self.use_redis:
            try:
                if component:
                    pattern = f"*:{component}:*"
                else:
                    pattern = "*"
                
                keys = self.redis_client.keys(pattern)
                if keys:
                    self.redis_client.delete(*keys)
            except Exception as e:
                logger.warning(f"Redis invalidation failed: {e}")
        else:
            if component:
                # Remove entries for specific component
                keys_to_remove = [
                    k for k in self.memory_cache.keys()
                    if k.startswith(f"{component}:")
                ]
                for k in keys_to_remove:
                    del self.memory_cache[k]
            else:
                self.memory_cache.clear()
    
    def get_stats(self) -> Dict[str, Any]:
        """Gets cache statistics."""
        if self.use_redis:
            try:
                info = self.redis_client.info('stats')
                return {
                    'type': 'redis',
                    'hits': info.get('keyspace_hits', 0),
                    'misses': info.get('keyspace_misses', 0),
                }
            except Exception:
                return {'type': 'redis', 'error': 'unavailable'}
        else:
            return {
                'type': 'memory',
                'entries': len(self.memory_cache),
            }


# Global cache instance
_cache_instance: Optional[IntelligentCache] = None


def get_cache() -> IntelligentCache:
    """Gets global cache instance."""
    global _cache_instance
    if _cache_instance is None:
        _cache_instance = IntelligentCache()
    return _cache_instance

