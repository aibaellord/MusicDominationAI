"""
Module 1.29: Cross-Platform Compatibility
Windows/Mac/Linux/iOS/Android
"""

import platform
import sys


class CrossPlatformChecker:
    """Check platform compatibility"""
    
    def get_platform(self) -> str:
        """Get current platform"""
        return platform.system().lower()
    
    def is_supported(self) -> bool:
        """Check if platform is supported"""
        platform_name = self.get_platform()
        return platform_name in ['windows', 'darwin', 'linux']







