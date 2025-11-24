"""
REST API Interface
Complete REST API for external access to all systems.
"""

from .rest_api import UltimateSystemAPI
from .endpoints import APIRouter

__all__ = [
    "UltimateSystemAPI",
    "APIRouter",
]




