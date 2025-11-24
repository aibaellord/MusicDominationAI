"""
Comprehensive Logging System
Logs all operations, errors, and performance metrics.
"""

import logging
import sys
from pathlib import Path
from typing import Optional
import json
from datetime import datetime


def setup_logging(
    log_file: Optional[str] = None,
    log_level: int = logging.INFO,
    console_output: bool = True
):
    """
    Set up comprehensive logging system.
    
    Args:
        log_file: Path to log file (optional)
        log_level: Logging level
        console_output: Whether to output to console
    """
    # Create logger
    logger = logging.getLogger("AuroraMaximus")
    logger.setLevel(log_level)
    
    # Clear existing handlers
    logger.handlers.clear()
    
    # Console handler
    if console_output:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(log_level)
        console_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        console_handler.setFormatter(console_formatter)
        logger.addHandler(console_handler)
    
    # File handler
    if log_file:
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(log_level)
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
        )
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)
    
    return logger


def log_error(error: Exception, context: Optional[dict] = None):
    """Log error with context."""
    logger = logging.getLogger("AuroraMaximus")
    
    error_info = {
        "error_type": type(error).__name__,
        "error_message": str(error),
        "timestamp": datetime.now().isoformat(),
        "context": context or {}
    }
    
    logger.error(f"Error: {json.dumps(error_info, indent=2)}")


def log_performance(operation: str, duration: float, metadata: Optional[dict] = None):
    """Log performance metrics."""
    logger = logging.getLogger("AuroraMaximus")
    
    perf_info = {
        "operation": operation,
        "duration_seconds": duration,
        "timestamp": datetime.now().isoformat(),
        "metadata": metadata or {}
    }
    
    logger.info(f"Performance: {json.dumps(perf_info, indent=2)}")

