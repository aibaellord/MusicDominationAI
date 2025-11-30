"""
Graceful Degradation
Graceful degradation strategies for service resilience.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
from enum import Enum

logger = logging.getLogger(__name__)


class DegradationLevel(Enum):
    """Degradation levels"""
    FULL = "full"  # Full functionality
    REDUCED = "reduced"  # Reduced functionality
    MINIMAL = "minimal"  # Minimal functionality
    OFFLINE = "offline"  # Service offline


class GracefulDegradation:
    """
    Graceful Degradation System.
    
    Capabilities:
    - Automatic fallback to degraded modes
    - Feature flags for degradation
    - Service health-based degradation
    - User experience preservation
    """
    
    def __init__(self):
        """Initialize Graceful Degradation"""
        self.degradation_level = DegradationLevel.FULL
        self.feature_flags: Dict[str, bool] = {}
        self.fallback_handlers: Dict[str, Callable] = {}
        
        logger.info("Graceful Degradation initialized")
    
    def set_degradation_level(self, level: DegradationLevel):
        """Set degradation level"""
        self.degradation_level = level
        logger.info(f"Degradation level set to: {level.value}")
    
    def register_fallback(self, feature: str, fallback_handler: Callable):
        """Register fallback handler for feature"""
        self.fallback_handlers[feature] = fallback_handler
    
    def execute_with_fallback(
        self,
        feature: str,
        primary_func: Callable,
        *args,
        **kwargs
    ) -> Any:
        """Execute with fallback if needed"""
        if self.degradation_level == DegradationLevel.OFFLINE:
            if feature in self.fallback_handlers:
                return self.fallback_handlers[feature](*args, **kwargs)
            raise Exception(f"Feature {feature} unavailable in offline mode")
        
        try:
            return primary_func(*args, **kwargs)
        except Exception as e:
            logger.warning(f"Primary function failed for {feature}, using fallback: {e}")
            if feature in self.fallback_handlers:
                return self.fallback_handlers[feature](*args, **kwargs)
            raise

