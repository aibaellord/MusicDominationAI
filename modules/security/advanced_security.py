"""
Advanced Security Features
Security for maximum quality processing API and services.
Authentication, authorization, rate limiting, and audit logging.
"""

from __future__ import annotations

from typing import Dict, Optional, List
from datetime import datetime, timedelta
from collections import defaultdict
import hashlib
import secrets
import time


class RateLimiter:
    """
    Advanced rate limiting for API endpoints.
    """
    
    def __init__(
        self,
        max_requests: int = 100,
        window_seconds: int = 60,
    ):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = defaultdict(list)
    
    def is_allowed(self, identifier: str) -> bool:
        """
        Check if request is allowed.
        
        Args:
            identifier: Client identifier (IP, user ID, etc.)
            
        Returns:
            True if allowed, False if rate limited
        """
        now = time.time()
        
        # Clean old requests
        if identifier in self.requests:
            self.requests[identifier] = [
                req_time for req_time in self.requests[identifier]
                if now - req_time < self.window_seconds
            ]
        
        # Check limit
        if len(self.requests[identifier]) >= self.max_requests:
            return False
        
        # Record request
        self.requests[identifier].append(now)
        return True
    
    def get_remaining(self, identifier: str) -> int:
        """Get remaining requests for identifier."""
        now = time.time()
        
        if identifier in self.requests:
            self.requests[identifier] = [
                req_time for req_time in self.requests[identifier]
                if now - req_time < self.window_seconds
            ]
            return max(0, self.max_requests - len(self.requests[identifier]))
        
        return self.max_requests


class APIKeyManager:
    """
    Manages API keys for authentication.
    """
    
    def __init__(self):
        self.api_keys = {}
        self.key_permissions = {}
    
    def generate_key(
        self,
        user_id: str,
        permissions: List[str],
        expires_days: Optional[int] = None,
    ) -> str:
        """
        Generate API key for user.
        
        Args:
            user_id: User identifier
            permissions: List of permissions
            expires_days: Optional expiration in days
            
        Returns:
            API key
        """
        # Generate secure key
        key = secrets.token_urlsafe(32)
        
        # Store key
        self.api_keys[key] = {
            "user_id": user_id,
            "created": datetime.now().isoformat(),
            "expires": (
                (datetime.now() + timedelta(days=expires_days)).isoformat()
                if expires_days else None
            ),
        }
        
        self.key_permissions[key] = permissions
        
        return key
    
    def validate_key(self, key: str) -> Optional[Dict]:
        """
        Validate API key.
        
        Args:
            key: API key to validate
            
        Returns:
            Key info if valid, None if invalid
        """
        if key not in self.api_keys:
            return None
        
        key_info = self.api_keys[key]
        
        # Check expiration
        if key_info["expires"]:
            expires = datetime.fromisoformat(key_info["expires"])
            if datetime.now() > expires:
                return None
        
        return {
            "user_id": key_info["user_id"],
            "permissions": self.key_permissions.get(key, []),
        }
    
    def revoke_key(self, key: str):
        """Revoke API key."""
        if key in self.api_keys:
            del self.api_keys[key]
        if key in self.key_permissions:
            del self.key_permissions[key]


class AuditLogger:
    """
    Audit logging for security and compliance.
    """
    
    def __init__(self, log_file: Optional[str] = None):
        self.log_file = log_file
        self.audit_log = []
    
    def log_event(
        self,
        event_type: str,
        user_id: Optional[str],
        details: Dict,
    ):
        """
        Log audit event.
        
        Args:
            event_type: Type of event
            user_id: User identifier
            details: Event details
        """
        event = {
            "timestamp": datetime.now().isoformat(),
            "event_type": event_type,
            "user_id": user_id,
            "details": details,
        }
        
        self.audit_log.append(event)
        
        # Write to file if specified
        if self.log_file:
            import json
            with open(self.log_file, 'a') as f:
                f.write(json.dumps(event) + '\n')
    
    def get_audit_trail(
        self,
        user_id: Optional[str] = None,
        event_type: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
    ) -> List[Dict]:
        """
        Get audit trail with filters.
        
        Args:
            user_id: Filter by user ID
            event_type: Filter by event type
            start_time: Filter by start time
            end_time: Filter by end time
            
        Returns:
            Filtered audit log
        """
        filtered = self.audit_log
        
        if user_id:
            filtered = [e for e in filtered if e.get("user_id") == user_id]
        
        if event_type:
            filtered = [e for e in filtered if e.get("event_type") == event_type]
        
        if start_time:
            filtered = [
                e for e in filtered
                if datetime.fromisoformat(e["timestamp"]) >= start_time
            ]
        
        if end_time:
            filtered = [
                e for e in filtered
                if datetime.fromisoformat(e["timestamp"]) <= end_time
            ]
        
        return filtered








