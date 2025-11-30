"""
Timeout Management
Timeout and deadline management to prevent cascading failures.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
import signal
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class TimeoutManager:
    """
    Timeout and Deadline Management System.
    
    Capabilities:
    - Timeout management for all operations
    - Deadline propagation
    - Timeout cascading prevention
    - Graceful timeout handling
    """
    
    def __init__(self):
        """Initialize Timeout Manager"""
        self.timeouts: Dict[str, float] = {}
        self.active_timeouts: Dict[str, Any] = {}
        
        logger.info("Timeout Manager initialized")
    
    def set_timeout(self, operation_id: str, timeout: float):
        """Set timeout for operation"""
        self.timeouts[operation_id] = timeout
    
    @contextmanager
    def timeout_context(self, operation_id: str, timeout: float):
        """Context manager for timeout"""
        import signal
        
        def timeout_handler(signum, frame):
            raise TimeoutError(f"Operation {operation_id} timed out after {timeout}s")
        
        # Set signal handler
        old_handler = signal.signal(signal.SIGALRM, timeout_handler)
        signal.alarm(int(timeout))
        
        try:
            yield
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, old_handler)
    
    async def async_timeout(
        self,
        coro,
        timeout: float,
        operation_id: Optional[str] = None
    ):
        """Async timeout wrapper"""
        try:
            return await asyncio.wait_for(coro, timeout=timeout)
        except asyncio.TimeoutError:
            if operation_id:
                logger.error(f"Operation {operation_id} timed out after {timeout}s")
            raise

