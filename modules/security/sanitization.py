"""
Input Sanitization
Advanced sanitization for security.
"""

from __future__ import annotations

from typing import Any, Dict
import html
import json
import re


class InputSanitizer:
    """
    Advanced input sanitization.
    """
    
    @staticmethod
    def sanitize_string(value: str) -> str:
        """Sanitize string input."""
        # Remove null bytes
        value = value.replace('\x00', '')
        
        # HTML escape
        value = html.escape(value)
        
        # Remove control characters
        value = re.sub(r'[\x00-\x1f\x7f-\x9f]', '', value)
        
        return value
    
    @staticmethod
    def sanitize_dict(data: Dict) -> Dict:
        """Sanitize dictionary."""
        sanitized = {}
        for key, value in data.items():
            # Sanitize key
            sanitized_key = InputSanitizer.sanitize_string(str(key))
            
            # Sanitize value
            if isinstance(value, str):
                sanitized_value = InputSanitizer.sanitize_string(value)
            elif isinstance(value, dict):
                sanitized_value = InputSanitizer.sanitize_dict(value)
            elif isinstance(value, list):
                sanitized_value = [
                    InputSanitizer.sanitize_string(str(v)) if isinstance(v, str) else v
                    for v in value
                ]
            else:
                sanitized_value = value
            
            sanitized[sanitized_key] = sanitized_value
        
        return sanitized
    
    @staticmethod
    def sanitize_json(json_string: str) -> str:
        """Sanitize JSON string."""
        try:
            # Parse and re-serialize to validate
            data = json.loads(json_string)
            sanitized_data = InputSanitizer.sanitize_dict(data)
            return json.dumps(sanitized_data)
        except json.JSONDecodeError:
            # Invalid JSON, return empty
            return "{}"
