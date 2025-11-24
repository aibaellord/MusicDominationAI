"""
Android Mobile Application
Mobile app for Ultimate System with standalone and client modes.
"""

from .app import UltimateSystemApp
from .mode_selector import ModeSelector
from .standalone_backend import StandaloneBackend

__all__ = ["UltimateSystemApp", "ModeSelector", "StandaloneBackend"]

