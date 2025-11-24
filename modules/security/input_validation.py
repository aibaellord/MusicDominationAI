"""
Advanced Input Validation
Comprehensive input validation and sanitization.
"""

from __future__ import annotations

from typing import Any, Dict, Optional
import numpy as np
import re
from pathlib import Path


class AdvancedInputValidator:
    """
    Advanced input validation for security and data integrity.
    """
    
    def __init__(self):
        self.max_file_size_mb = 500  # 500 MB max
        self.allowed_audio_formats = {'.wav', '.flac', '.mp3', '.m4a', '.aac', '.ogg'}
        self.max_audio_duration_seconds = 3600  # 1 hour max
    
    def validate_audio(
        self,
        audio: np.ndarray,
        sr: int = 44100,
    ) -> tuple[bool, Optional[str]]:
        """
        Validate audio data.
        
        Args:
            audio: Audio array
            sr: Sample rate
            
        Returns:
            (is_valid, error_message)
        """
        # Check type
        if not isinstance(audio, np.ndarray):
            return False, "Audio must be numpy array"
        
        # Check dtype
        if audio.dtype not in [np.float32, np.float64]:
            return False, "Audio must be float32 or float64"
        
        # Check shape
        if audio.ndim > 2:
            return False, "Audio must be 1D or 2D array"
        
        # Check length
        duration = len(audio) / sr if len(audio) > 0 else 0
        if duration > self.max_audio_duration_seconds:
            return False, f"Audio duration exceeds maximum ({self.max_audio_duration_seconds}s)"
        
        if len(audio) == 0:
            return False, "Audio is empty"
        
        # Check for NaN or Inf
        if np.any(np.isnan(audio)) or np.any(np.isinf(audio)):
            return False, "Audio contains NaN or Inf values"
        
        # Check range (should be normalized)
        max_val = np.max(np.abs(audio))
        if max_val > 2.0:  # Allow some headroom
            return False, f"Audio values out of range (max: {max_val})"
        
        return True, None
    
    def validate_file_path(
        self,
        file_path: str,
    ) -> tuple[bool, Optional[str]]:
        """
        Validate file path.
        
        Args:
            file_path: File path
            
        Returns:
            (is_valid, error_message)
        """
        try:
            path = Path(file_path)
            
            # Check for path traversal
            if '..' in str(path) or path.is_absolute() and not str(path).startswith('/allowed/path'):
                return False, "Invalid file path"
            
            # Check extension
            if path.suffix.lower() not in self.allowed_audio_formats:
                return False, f"File format not allowed: {path.suffix}"
            
            # Check if file exists
            if not path.exists():
                return False, "File does not exist"
            
            # Check file size
            file_size_mb = path.stat().st_size / (1024 * 1024)
            if file_size_mb > self.max_file_size_mb:
                return False, f"File size exceeds maximum ({self.max_file_size_mb}MB)"
            
            return True, None
            
        except Exception as e:
            return False, f"Error validating file path: {str(e)}"
    
    def sanitize_filename(self, filename: str) -> str:
        """
        Sanitize filename for security.
        
        Args:
            filename: Original filename
            
        Returns:
            Sanitized filename
        """
        # Remove path components
        filename = Path(filename).name
        
        # Remove dangerous characters
        filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
        
        # Remove leading/trailing dots and spaces
        filename = filename.strip('. ')
        
        # Limit length
        if len(filename) > 255:
            filename = filename[:255]
        
        return filename
    
    def validate_processing_mode(self, mode: str) -> tuple[bool, Optional[str]]:
        """Validate processing mode."""
        allowed_modes = {"fast", "balanced", "maximum"}
        if mode not in allowed_modes:
            return False, f"Invalid mode: {mode}. Must be one of {allowed_modes}"
        return True, None
    
    def validate_enhancement_config(self, config: Dict) -> tuple[bool, Optional[str]]:
        """Validate enhancement configuration."""
        # Check all phase keys are boolean
        for key in config.keys():
            if key.startswith("phase") and not isinstance(config[key], bool):
                return False, f"Invalid config value for {key}: must be boolean"
        
        return True, None
