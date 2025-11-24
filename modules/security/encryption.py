"""
Data Encryption
Encryption for sensitive data.
"""

from __future__ import annotations

from typing import Optional
import hashlib
import secrets
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
import base64


class DataEncryption:
    """
    Data encryption for sensitive information.
    """
    
    def __init__(self, password: Optional[str] = None):
        if password:
            # Derive key from password
            kdf = PBKDF2HMAC(
                algorithm=hashes.SHA256(),
                length=32,
                salt=b'auroramaximus_salt',  # In production, use random salt
                iterations=100000,
                backend=default_backend()
            )
            key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        else:
            # Generate random key
            key = Fernet.generate_key()
        
        self.cipher = Fernet(key)
    
    def encrypt(self, data: bytes) -> bytes:
        """Encrypt data."""
        return self.cipher.encrypt(data)
    
    def decrypt(self, encrypted_data: bytes) -> bytes:
        """Decrypt data."""
        return self.cipher.decrypt(encrypted_data)
    
    def hash_sensitive_data(self, data: str) -> str:
        """Hash sensitive data (one-way)."""
        return hashlib.sha256(data.encode()).hexdigest()
    
    def generate_secure_token(self, length: int = 32) -> str:
        """Generate secure random token."""
        return secrets.token_urlsafe(length)








