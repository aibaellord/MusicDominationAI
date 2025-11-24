"""
Comprehensive Error Recovery
Advanced error handling and recovery for maximum quality processing.
"""

from __future__ import annotations

from typing import Dict, Optional, Callable, Any
import traceback
import logging
from enum import Enum

logger = logging.getLogger(__name__)


class ErrorSeverity(Enum):
    """Error severity levels."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ComprehensiveErrorRecovery:
    """
    Comprehensive error recovery system.
    """
    
    def __init__(self):
        self.error_history = []
        self.recovery_strategies = {}
        self.fallback_processors = {}
    
    def register_recovery_strategy(
        self,
        error_type: type,
        strategy: Callable,
        severity: ErrorSeverity = ErrorSeverity.MEDIUM,
    ):
        """Register recovery strategy for error type."""
        self.recovery_strategies[error_type] = {
            "strategy": strategy,
            "severity": severity,
        }
    
    def register_fallback_processor(
        self,
        processor_name: str,
        fallback_processor: Callable,
    ):
        """Register fallback processor."""
        self.fallback_processors[processor_name] = fallback_processor
    
    def process_with_recovery(
        self,
        processor: Callable,
        *args,
        **kwargs,
    ) -> tuple[Any, Optional[Dict]]:
        """
        Process with automatic error recovery.
        
        Args:
            processor: Processing function
            *args: Positional arguments
            **kwargs: Keyword arguments
            
        Returns:
            (result, error_info)
        """
        try:
            result = processor(*args, **kwargs)
            return result, None
        except Exception as e:
            error_info = self._handle_error(e, processor, args, kwargs)
            
            # Try recovery
            recovered_result = self._attempt_recovery(e, processor, args, kwargs)
            
            if recovered_result is not None:
                return recovered_result, error_info
            
            # If recovery failed, try fallback
            fallback_result = self._try_fallback(processor, args, kwargs)
            
            if fallback_result is not None:
                return fallback_result, error_info
            
            # All recovery failed, re-raise
            raise
    
    def _handle_error(
        self,
        error: Exception,
        processor: Callable,
        args: tuple,
        kwargs: dict,
    ) -> Dict:
        """Handle error and log information."""
        error_info = {
            "error_type": type(error).__name__,
            "error_message": str(error),
            "traceback": traceback.format_exc(),
            "processor": processor.__name__ if hasattr(processor, '__name__') else str(processor),
            "args": str(args)[:100],  # Truncate
            "kwargs": str(kwargs)[:100],  # Truncate
        }
        
        self.error_history.append(error_info)
        logger.error(f"Error in {processor}: {error}")
        
        return error_info
    
    def _attempt_recovery(
        self,
        error: Exception,
        processor: Callable,
        args: tuple,
        kwargs: dict,
    ) -> Optional[Any]:
        """Attempt to recover from error."""
        error_type = type(error)
        
        if error_type in self.recovery_strategies:
            strategy_info = self.recovery_strategies[error_type]
            strategy = strategy_info["strategy"]
            
            try:
                return strategy(error, processor, args, kwargs)
            except Exception as recovery_error:
                logger.warning(f"Recovery strategy failed: {recovery_error}")
        
        return None
    
    def _try_fallback(
        self,
        processor: Callable,
        args: tuple,
        kwargs: dict,
    ) -> Optional[Any]:
        """Try fallback processor."""
        processor_name = processor.__name__ if hasattr(processor, '__name__') else str(processor)
        
        if processor_name in self.fallback_processors:
            fallback = self.fallback_processors[processor_name]
            try:
                return fallback(*args, **kwargs)
            except Exception as fallback_error:
                logger.warning(f"Fallback processor failed: {fallback_error}")
        
        return None
    
    def get_error_statistics(self) -> Dict:
        """Get error statistics."""
        if not self.error_history:
            return {"total_errors": 0}
        
        error_types = {}
        for error in self.error_history:
            error_type = error["error_type"]
            error_types[error_type] = error_types.get(error_type, 0) + 1
        
        return {
            "total_errors": len(self.error_history),
            "errors_by_type": error_types,
            "recent_errors": self.error_history[-10:],  # Last 10 errors
        }


class GracefulDegradation:
    """
    Graceful degradation when resources are limited.
    """
    
    def __init__(self):
        self.degradation_levels = {
            "full": {"phases": [1, 2, 3, 4, 5, 6, 7]},
            "high": {"phases": [1, 2, 4, 5]},
            "medium": {"phases": [2, 4]},
            "low": {"phases": [2]},
            "minimal": {"phases": []},
        }
    
    def get_degraded_config(
        self,
        current_level: str,
        resource_constraints: Dict,
    ) -> Dict:
        """
        Get degraded configuration based on constraints.
        
        Args:
            current_level: Current quality level
            resource_constraints: Resource constraints (CPU, memory, etc.)
            
        Returns:
            Degraded configuration
        """
        # Determine degradation level
        if resource_constraints.get("cpu_usage", 0.0) > 0.9:
            level = "low"
        elif resource_constraints.get("cpu_usage", 0.0) > 0.7:
            level = "medium"
        elif resource_constraints.get("memory_usage", 0.0) > 0.9:
            level = "medium"
        else:
            level = current_level
        
        # Get phase configuration
        phases = self.degradation_levels.get(level, {}).get("phases", [])
        
        config = {}
        for phase_num in range(1, 8):
            config[f"phase{phase_num}"] = phase_num in phases
        
        return config
