"""
Ultimate System REST API
Complete REST API for all systems.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

from ..master_integration import MasterIntegration

logger = logging.getLogger(__name__)


class UltimateSystemAPI:
    """
    REST API for Ultimate System.
    
    Endpoints:
    - POST /api/v1/execute - Execute command
    - GET /api/v1/status - Get system status
    - GET /api/v1/systems - List all systems
    - POST /api/v1/synergy - Create synergy connection
    - GET /api/v1/analytics - Get analytics
    """
    
    def __init__(self, master: MasterIntegration):
        """Initialize Ultimate System API"""
        self.master = master
        
        logger.info("Ultimate System API initialized")
    
    async def execute_command(
        self,
        command: str,
        parameters: Dict[str, Any],
        systems: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """Execute command via API"""
        result = await self.master.execute_ultimate_command(
            command=command,
            parameters=parameters,
            systems=systems
        )
        
        return {
            "success": True,
            "command": command,
            "result": result
        }
    
    async def get_status(self) -> Dict[str, Any]:
        """Get system status via API"""
        status = self.master.get_complete_status()
        
        return {
            "success": True,
            "status": status
        }
    
    async def list_systems(self) -> Dict[str, Any]:
        """List all systems via API"""
        systems = list(self.master.synergy_engine.registered_systems.keys())
        
        return {
            "success": True,
            "systems": systems,
            "count": len(systems)
        }
    
    async def create_synergy(
        self,
        system_a: str,
        system_b: str,
        synergy_type: str = "amplification"
    ) -> Dict[str, Any]:
        """Create synergy connection via API"""
        result = await self.master.synergy_engine.create_synergy_connection(
            system_a=system_a,
            system_b=system_b,
            synergy_type=synergy_type
        )
        
        return {
            "success": True,
            "result": result
        }
    
    async def get_analytics(self, system: Optional[str] = None) -> Dict[str, Any]:
        """Get analytics via API"""
        if system:
            analytics = await self.master.analytics_engine.analyze_system(system)
        else:
            analytics = self.master.analytics_engine.get_system_status()
        
        return {
            "success": True,
            "analytics": analytics
        }




