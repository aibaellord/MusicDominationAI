"""
Existence Verification & Control System
Verify and control existence itself - what exists, what doesn't, and what can exist.
"""

from .verification.existence_engine import ExistenceVerificationEngine
from .control.existence_control import ExistenceControlEngine
from .operations.creation_deletion import ExistenceCreationDeletion

__all__ = [
    "ExistenceVerificationEngine",
    "ExistenceControlEngine",
    "ExistenceCreationDeletion",
]




