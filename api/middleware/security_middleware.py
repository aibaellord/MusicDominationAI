"""
Security Middleware
Security middleware for API endpoints.
"""

from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable

from modules.security.advanced_security import RateLimiter, APIKeyManager, AuditLogger
from modules.security.input_validation import ComprehensiveInputValidator


class SecurityMiddleware(BaseHTTPMiddleware):
    """
    Security middleware for API.
    """
    
    def __init__(self, app):
        super().__init__(app)
        self.rate_limiter = RateLimiter(max_requests=100, window_seconds=60)
        self.api_key_manager = APIKeyManager()
        self.audit_logger = AuditLogger()
        self.input_validator = ComprehensiveInputValidator()
    
    async def dispatch(self, request: Request, call_next: Callable):
        """Process request with security checks."""
        # Rate limiting
        client_id = request.client.host if request.client else "unknown"
        if not self.rate_limiter.is_allowed(client_id):
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Rate limit exceeded"
            )
        
        # API key validation (for protected endpoints)
        if request.url.path.startswith("/api/"):
            api_key = request.headers.get("X-API-Key")
            if api_key:
                key_info = self.api_key_manager.validate_key(api_key)
                if not key_info:
                    raise HTTPException(
                        status_code=status.HTTP_401_UNAUTHORIZED,
                        detail="Invalid API key"
                    )
        
        # Audit logging
        self.audit_logger.log_event(
            event_type="api_request",
            user_id=request.headers.get("X-User-ID"),
            details={
                "path": str(request.url.path),
                "method": request.method,
                "client": client_id,
            },
        )
        
        # Process request
        response = await call_next(request)
        
        # Add security headers
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        
        return response

