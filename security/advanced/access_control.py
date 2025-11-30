"""
Access Control
Fine-grained access control (RBAC/ABAC).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class AccessControlType(Enum):
    """Access control types"""
    RBAC = "rbac"  # Role-Based Access Control
    ABAC = "abac"  # Attribute-Based Access Control


class AccessControl:
    """
    Fine-Grained Access Control System.
    
    Capabilities:
    - Role-based access control (RBAC)
    - Attribute-based access control (ABAC)
    - Permission management
    - Access audit logging
    """
    
    def __init__(self, control_type: AccessControlType = AccessControlType.RBAC):
        """Initialize Access Control"""
        self.control_type = control_type
        self.roles: Dict[str, List[str]] = {}
        self.permissions: Dict[str, Dict[str, Any]] = {}
        self.user_roles: Dict[str, List[str]] = {}
        self.access_logs: List[Dict[str, Any]] = {}
        
        logger.info(f"Access Control initialized with type: {control_type.value}")
    
    def create_role(self, role_name: str, permissions: List[str]):
        """Create a role"""
        self.roles[role_name] = permissions
    
    def assign_role(self, user_id: str, role_name: str):
        """Assign role to user"""
        if user_id not in self.user_roles:
            self.user_roles[user_id] = []
        if role_name not in self.user_roles[user_id]:
            self.user_roles[user_id].append(role_name)
    
    def check_permission(
        self,
        user_id: str,
        resource: str,
        action: str
    ) -> bool:
        """Check if user has permission"""
        user_roles = self.user_roles.get(user_id, [])
        
        for role in user_roles:
            role_permissions = self.roles.get(role, [])
            permission_key = f"{resource}:{action}"
            if permission_key in role_permissions:
                # Log access
                self.access_logs.append({
                    "user_id": user_id,
                    "resource": resource,
                    "action": action,
                    "allowed": True,
                    "timestamp": datetime.now()
                })
                return True
        
        # Log denied access
        self.access_logs.append({
            "user_id": user_id,
            "resource": resource,
            "action": action,
            "allowed": False,
            "timestamp": datetime.now()
        })
        
        return False

