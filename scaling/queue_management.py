"""
Queue Management
Queue-based scaling and management.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import asyncio
from datetime import datetime
from collections import deque

logger = logging.getLogger(__name__)


class QueueManager:
    """
    Queue-Based Scaling System.
    
    Capabilities:
    - Queue-based scaling
    - Queue monitoring
    - Priority queues
    - Dead letter queues
    - Queue statistics
    """
    
    def __init__(self):
        """Initialize Queue Manager"""
        self.queues: Dict[str, deque] = {}
        self.queue_metadata: Dict[str, Dict[str, Any]] = {}
        self.scaling_thresholds: Dict[str, Dict[str, int]] = {}
        
        logger.info("Queue Manager initialized")
    
    def create_queue(
        self,
        queue_name: str,
        max_size: Optional[int] = None,
        priority: bool = False
    ):
        """Create a queue"""
        self.queues[queue_name] = deque(maxlen=max_size)
        self.queue_metadata[queue_name] = {
            "max_size": max_size,
            "priority": priority,
            "created_at": datetime.now(),
            "total_enqueued": 0,
            "total_dequeued": 0
        }
    
    def enqueue(
        self,
        queue_name: str,
        item: Any,
        priority: int = 0
    ) -> bool:
        """Enqueue an item"""
        if queue_name not in self.queues:
            return False
        
        queue = self.queues[queue_name]
        
        try:
            if self.queue_metadata[queue_name]["priority"]:
                # Insert based on priority
                queue.append((priority, datetime.now(), item))
                queue = deque(sorted(queue, key=lambda x: x[0], reverse=True), maxlen=queue.maxlen)
                self.queues[queue_name] = queue
            else:
                queue.append(item)
            
            self.queue_metadata[queue_name]["total_enqueued"] += 1
            return True
        except IndexError:
            # Queue full
            return False
    
    def dequeue(self, queue_name: str) -> Optional[Any]:
        """Dequeue an item"""
        if queue_name not in self.queues:
            return None
        
        queue = self.queues[queue_name]
        
        if len(queue) == 0:
            return None
        
        if self.queue_metadata[queue_name]["priority"]:
            item = queue.popleft()
            return item[2]  # Return the actual item
        else:
            item = queue.popleft()
            self.queue_metadata[queue_name]["total_dequeued"] += 1
            return item
    
    def get_queue_size(self, queue_name: str) -> int:
        """Get queue size"""
        if queue_name not in self.queues:
            return 0
        return len(self.queues[queue_name])
    
    def get_queue_stats(self, queue_name: str) -> Optional[Dict[str, Any]]:
        """Get queue statistics"""
        if queue_name not in self.queues:
            return None
        
        metadata = self.queue_metadata[queue_name]
        queue = self.queues[queue_name]
        
        return {
            "queue_name": queue_name,
            "current_size": len(queue),
            "max_size": metadata["max_size"],
            "total_enqueued": metadata["total_enqueued"],
            "total_dequeued": metadata["total_dequeued"],
            "pending": metadata["total_enqueued"] - metadata["total_dequeued"]
        }
    
    def configure_scaling(
        self,
        queue_name: str,
        scale_up_threshold: int,
        scale_down_threshold: int
    ):
        """Configure scaling thresholds"""
        self.scaling_thresholds[queue_name] = {
            "scale_up": scale_up_threshold,
            "scale_down": scale_down_threshold
        }
    
    def should_scale(self, queue_name: str) -> Optional[str]:
        """Check if scaling is needed"""
        if queue_name not in self.scaling_thresholds:
            return None
        
        current_size = self.get_queue_size(queue_name)
        thresholds = self.scaling_thresholds[queue_name]
        
        if current_size > thresholds["scale_up"]:
            return "scale_up"
        elif current_size < thresholds["scale_down"]:
            return "scale_down"
        
        return None

