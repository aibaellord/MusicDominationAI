"""
Automatic Retry System
Intelligent retry with exponential backoff and circuit breaker.
"""

from __future__ import annotations

from typing import Callable, Optional, Dict, Any
import time
import random
from enum import Enum


class CircuitState(Enum):
    """Circuit breaker states."""
    CLOSED = "closed"  # Normal operation
    OPEN = "open"  # Failing, don't try
    HALF_OPEN = "half_open"  # Testing if recovered


class AutomaticRetry:
    """
    Automatic retry with exponential backoff and circuit breaker.
    """
    
    def __init__(
        self,
        max_retries: int = 3,
        initial_backoff: float = 1.0,
        max_backoff: float = 60.0,
        circuit_breaker_threshold: int = 5,
    ):
        self.max_retries = max_retries
        self.initial_backoff = initial_backoff
        self.max_backoff = max_backoff
        self.circuit_breaker_threshold = circuit_breaker_threshold
        
        # Circuit breaker state
        self.circuit_state = CircuitState.CLOSED
        self.failure_count = 0
        self.last_failure_time = 0.0
        self.circuit_open_until = 0.0
    
    def execute_with_retry(
        self,
        func: Callable,
        *args,
        **kwargs,
    ) -> tuple[Any, Optional[Dict]]:
        """
        Execute function with automatic retry.
        
        Args:
            func: Function to execute
            *args: Positional arguments
            **kwargs: Keyword arguments
            
        Returns:
            (result, retry_info)
        """
        # Check circuit breaker
        if self.circuit_state == CircuitState.OPEN:
            if time.time() < self.circuit_open_until:
                # Circuit still open
                return None, {
                    "error": "Circuit breaker is OPEN",
                    "retries_attempted": 0,
                }
            else:
                # Try half-open
                self.circuit_state = CircuitState.HALF_OPEN
        
        retry_info = {
            "retries_attempted": 0,
            "total_time": 0.0,
        }
        
        last_error = None
        
        for attempt in range(self.max_retries + 1):
            try:
                start_time = time.time()
                result = func(*args, **kwargs)
                elapsed = time.time() - start_time
                
                # Success - reset circuit breaker
                if self.circuit_state == CircuitState.HALF_OPEN:
                    self.circuit_state = CircuitState.CLOSED
                self.failure_count = 0
                
                retry_info["retries_attempted"] = attempt
                retry_info["total_time"] = elapsed
                retry_info["success"] = True
                
                return result, retry_info
                
            except Exception as e:
                last_error = e
                retry_info["retries_attempted"] = attempt + 1
                retry_info["last_error"] = str(e)
                
                # Update circuit breaker
                self.failure_count += 1
                self.last_failure_time = time.time()
                
                if self.failure_count >= self.circuit_breaker_threshold:
                    self.circuit_state = CircuitState.OPEN
                    self.circuit_open_until = time.time() + 60.0  # Open for 60 seconds
                
                # If not last attempt, wait and retry
                if attempt < self.max_retries:
                    backoff = min(
                        self.initial_backoff * (2 ** attempt),
                        self.max_backoff
                    )
                    # Add jitter
                    backoff += random.uniform(0, backoff * 0.1)
                    time.sleep(backoff)
        
        # All retries failed
        retry_info["success"] = False
        retry_info["final_error"] = str(last_error)
        
        return None, retry_info
    
    def reset_circuit_breaker(self):
        """Reset circuit breaker to closed state."""
        self.circuit_state = CircuitState.CLOSED
        self.failure_count = 0
        self.circuit_open_until = 0.0
