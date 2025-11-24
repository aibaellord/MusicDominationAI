"""
Module 1.24: Manual Override Hooks
Human-in-the-loop integration
"""

from typing import Callable, Optional, Any


class ManualOverrideHooks:
    """Hooks for manual overrides"""
    
    def __init__(self):
        self.hooks: Dict[str, Callable] = {}
    
    def register_hook(self, name: str, callback: Callable):
        """Register override hook"""
        self.hooks[name] = callback
    
    def call_hook(self, name: str, *args, **kwargs) -> Optional[Any]:
        """Call override hook"""
        if name in self.hooks:
            return self.hooks[name](*args, **kwargs)
        return None







