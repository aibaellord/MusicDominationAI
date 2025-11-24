"""
Comprehensive Error Handling
Handles all errors gracefully with detailed reporting.
"""

import traceback
import sys
from typing import Optional, Dict, Any
import logging

logger = logging.getLogger(__name__)


class AuroraMaximusError(Exception):
    """Base exception for AuroraMaximus."""
    pass


class ProcessingError(AuroraMaximusError):
    """Error during audio processing."""
    pass


class QualityError(AuroraMaximusError):
    """Error with quality validation."""
    pass


class DeviceError(AuroraMaximusError):
    """Error with device detection/optimization."""
    pass


def handle_error(error: Exception, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """
    Handle error comprehensively.
    
    Args:
        error: Exception that occurred
        context: Additional context
        
    Returns:
        Error report dictionary
    """
    error_report = {
        "error_type": type(error).__name__,
        "error_message": str(error),
        "traceback": traceback.format_exc(),
        "context": context or {}
    }
    
    # Log error
    logger.error(f"Error occurred: {error_report}")
    
    # Would send to crash reporting service
    # send_to_crash_reporting(error_report)
    
    return error_report


def safe_process(func):
    """Decorator for safe processing with error handling."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            error_report = handle_error(e, {"function": func.__name__})
            # Return error result instead of crashing
            return {
                "success": False,
                "error": error_report
            }
    return wrapper

