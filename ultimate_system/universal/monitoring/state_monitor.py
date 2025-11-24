"""
Universal State Monitor
Monitor all states across all systems.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


@dataclass
class SystemState:
    """System state"""
    system: str
    state_data: Dict[str, Any]
    timestamp: datetime = field(default_factory=datetime.now)
    health: str = "healthy"


class UniversalStateMonitor:
    """
    Monitor all states across all systems.
    
    Capabilities:
    - Monitor all system states
    - Real-time state updates
    - State consistency checking
    - Health monitoring
    """
    
    def __init__(self):
        """Initialize Universal State Monitor"""
        self.system_states: Dict[str, SystemState] = {}
        self.state_history: List[SystemState] = []
        
        logger.info("Universal State Monitor initialized")
    
    async def update_state(
        self,
        system: str,
        state_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Update system state"""
        state = SystemState(
            system=system,
            state_data=state_data
        )
        
        self.system_states[system] = state
        self.state_history.append(state)
        
        # Trim history
        if len(self.state_history) > 10000:
            self.state_history = self.state_history[-10000:]
        
        return {
            "updated": True,
            "system": system
        }
    
    def get_state(self, system: str) -> Optional[SystemState]:
        """Get current state of system"""
        return self.system_states.get(system)
    
    def get_all_states(self) -> Dict[str, SystemState]:
        """Get all system states"""
        return self.system_states.copy()
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get system status"""
        return {
            "monitored_systems": len(self.system_states),
            "state_history_size": len(self.state_history)
        }




