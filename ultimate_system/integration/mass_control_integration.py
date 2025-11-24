"""
Mass Control Integration
Integrate ultimate_system with existing mass_control architecture.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging

from ..universal.control.master_control import UniversalControlInterface
from ..universal.orchestration.unified_orchestrator import UniversalOrchestrator

logger = logging.getLogger(__name__)


class MassControlIntegration:
    """
    Integration between ultimate_system and mass_control.
    
    Capabilities:
    - Bridge ultimate_system capabilities with mass_control
    - Enable mass_control to use ultimate_system features
    - Unified interface for both systems
    """
    
    def __init__(
        self,
        universal_control: UniversalControlInterface,
        universal_orchestrator: UniversalOrchestrator
    ):
        """Initialize Mass Control Integration"""
        self.universal_control = universal_control
        self.universal_orchestrator = universal_orchestrator
        
        logger.info("Mass Control Integration initialized")
    
    async def execute_mass_control_with_ultimate(
        self,
        operation_type: str,
        parameters: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute mass control operation using ultimate system capabilities"""
        # Map mass_control operations to ultimate_system commands
        system_map = {
            "influence": "reality",
            "economic": "probability",
            "information": "existence",
            "social": "consciousness",
            "physical": "biological"
        }
        
        target_system = system_map.get(operation_type, "universal")
        
        from ..universal.control.master_control import UniversalCommand
        
        command = UniversalCommand(
            command_id=f"mass_control_{operation_type}",
            system=target_system,
            action="execute",
            parameters=parameters
        )
        
        result = await self.universal_control.execute_command(command)
        
        return {
            "integrated": True,
            "operation_type": operation_type,
            "result": result
        }
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get system status"""
        return {
            "integrated": True,
            "universal_control_status": self.universal_control.get_system_status()
        }




