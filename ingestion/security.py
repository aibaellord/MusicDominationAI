"""
Security Hardening
Input validation, rate limiting, authentication helpers.
"""

from __future__ import annotations

import hashlib
import hmac
import time
import os
from typing import Optional, Dict, Any
from functools import wraps
from collections import defaultdict
from datetime import datetime, timedelta

from fastapi import HTTPException, Request
import logging

logger = logging.getLogger(__name__)


class RateLimiter:
    """
    Simple in-memory rate limiter (use Redis in production).
    """
    
    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests: Dict[str, list] = defaultdict(list)
    
    def is_allowed(self, key: str) -> bool:
        """Check if request is allowed"""
        now = time.time()
        # Clean old entries
        self.requests[key] = [
            ts for ts in self.requests[key]
            if now - ts < self.window_seconds
        ]
        
        # Check limit
        if len(self.requests[key]) >= self.max_requests:
            return False
        
        # Record request
        self.requests[key].append(now)
        return True
    
    def get_remaining(self, key: str) -> int:
        """Get remaining requests in window"""
        now = time.time()
        self.requests[key] = [
            ts for ts in self.requests[key]
            if now - ts < self.window_seconds
        ]
        return max(0, self.max_requests - len(self.requests[key]))


# Global rate limiter
_rate_limiter = RateLimiter(max_requests=100, window_seconds=60)


def get_client_ip(request: Request) -> str:
    """Extract client IP from request"""
    if request.client:
        return request.client.host
    return "unknown"


def rate_limit(max_requests: int = 100, window_seconds: int = 60):
    """
    Decorator for rate limiting endpoints.
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(request: Request, *args, **kwargs):
            client_ip = get_client_ip(request)
            limiter = RateLimiter(max_requests=max_requests, window_seconds=window_seconds)
            
            if not limiter.is_allowed(client_ip):
                raise HTTPException(
                    status_code=429,
                    detail=f"Rate limit exceeded. Max {max_requests} requests per {window_seconds} seconds."
                )
            
            return await func(request, *args, **kwargs)
        return wrapper
    return decorator


def validate_audio_file(file_content: bytes, filename: str) -> tuple[bool, Optional[str]]:
    """
    Validate uploaded audio file.
    
    Returns:
        (is_valid, error_message)
    """
    # Check file size (max 500MB)
    max_size = 500 * 1024 * 1024
    if len(file_content) > max_size:
        return False, f"File size {len(file_content)} exceeds maximum {max_size} bytes"
    
    # Check extension
    valid_extensions = {".wav", ".flac", ".mp3", ".m4a", ".aiff"}
    ext = os.path.splitext(filename.lower())[1]
    if ext not in valid_extensions:
        return False, f"Invalid file extension: {ext}. Allowed: {', '.join(valid_extensions)}"
    
    # Check magic bytes (basic file type validation)
    magic_bytes = file_content[:12]
    
    # WAV: RIFF...WAVE
    if magic_bytes[:4] == b"RIFF" and magic_bytes[8:12] == b"WAVE":
        return True, None
    
    # FLAC: fLaC
    if magic_bytes[:4] == b"fLaC":
        return True, None
    
    # MP3: ID3 or FF FB/FA/F3/F2
    if magic_bytes[:3] == b"ID3" or magic_bytes[0] == 0xFF and (magic_bytes[1] & 0xE0) == 0xE0:
        return True, None
    
    # AIFF: FORM...AIFF
    if magic_bytes[:4] == b"FORM" and b"AIFF" in magic_bytes[8:12]:
        return True, None
    
    # M4A: ftyp
    if b"ftyp" in magic_bytes[:12]:
        return True, None
    
    return False, "File type could not be validated from magic bytes"


def sanitize_filename(filename: str) -> str:
    """Sanitize filename to prevent path traversal"""
    # Remove path components
    filename = os.path.basename(filename)
    # Remove dangerous characters
    dangerous = ["..", "/", "\\", "\x00"]
    for d in dangerous:
        filename = filename.replace(d, "")
    return filename


def compute_file_hash(file_content: bytes) -> str:
    """Compute SHA256 hash of file content"""
    return hashlib.sha256(file_content).hexdigest()


def verify_webhook_signature(payload: bytes, signature: str, secret: str) -> bool:
    """Verify webhook signature (HMAC-SHA256)"""
    expected = hmac.new(
        secret.encode(),
        payload,
        hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(expected, signature)

