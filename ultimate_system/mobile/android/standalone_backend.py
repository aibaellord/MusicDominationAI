"""
Standalone Backend
Lightweight Python backend for standalone mobile mode.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import asyncio

# Import only essential components for standalone mode
try:
    from ...master_integration import MasterIntegration
    FULL_BACKEND_AVAILABLE = True
except ImportError:
    FULL_BACKEND_AVAILABLE = False

logger = logging.getLogger(__name__)


class StandaloneBackend:
    """
    Standalone backend for mobile app.
    
    Provides lightweight backend functionality when running standalone.
    """
    
    def __init__(self):
        """Initialize standalone backend"""
        self.master = None
        
        if FULL_BACKEND_AVAILABLE:
            try:
                self.master = MasterIntegration()
                logger.info("Standalone backend initialized with full capabilities")
            except Exception as e:
                logger.warning(f"Could not initialize full backend: {e}")
                logger.info("Running in limited mode")
        else:
            logger.info("Running in limited standalone mode")
    
    def get_status(self) -> Dict[str, Any]:
        """Get system status"""
        if self.master:
            return self.master.get_complete_status()
        else:
            return {
                "total_systems": 0,
                "total_use_cases": 0,
                "synergy_amplification": 0.0,
                "mode": "limited"
            }
    
    async def execute_command_async(
        self,
        command: str,
        parameters: Dict[str, Any],
        systems: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Execute command asynchronously"""
        if self.master:
            return await self.master.execute_ultimate_command(
                command=command,
                parameters=parameters,
                systems=systems
            )
        else:
            return {
                "executed": False,
                "error": "Full backend not available in standalone mode",
                "command": command
            }
    
    def execute_command(
        self,
        command: str,
        parameters: Dict[str, Any],
        systems: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Execute command synchronously"""
        if self.master:
            try:
                loop = asyncio.get_event_loop()
            except RuntimeError:
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
            
            return loop.run_until_complete(
                self.execute_command_async(command, parameters, systems)
            )
        else:
            return {
                "executed": False,
                "error": "Full backend not available in standalone mode",
                "command": command
            }

