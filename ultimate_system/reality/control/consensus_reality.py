"""
Consensus Reality Controller
Control what is considered "real" by consensus.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Set
import logging
from datetime import datetime
from dataclasses import dataclass, field
from collections import defaultdict

logger = logging.getLogger(__name__)


@dataclass
class ConsensusState:
    """Consensus state"""
    consensus_id: str
    reality_id: str
    consensus_level: float
    participants: Set[str]
    consensus_data: Dict[str, Any]
    created_at: datetime = field(default_factory=datetime.now)


class ConsensusRealityController:
    """
    Controller for consensus reality.
    
    Capabilities:
    - Control consensus reality
    - Manage participants
    - Manipulate consensus levels
    - Synchronize consensus across groups
    """
    
    def __init__(self):
        """Initialize Consensus Reality Controller"""
        self.consensus_states: Dict[str, ConsensusState] = {}
        self.participant_consensus: Dict[str, Dict[str, float]] = defaultdict(dict)
        
        logger.info("Consensus Reality Controller initialized")
    
    async def establish_consensus(
        self,
        reality_id: str,
        participants: Set[str],
        consensus_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Establish consensus"""
        consensus_id = f"consensus_{reality_id}"
        
        # Calculate consensus level
        consensus_level = self._calculate_consensus_level(participants, consensus_data)
        
        state = ConsensusState(
            consensus_id=consensus_id,
            reality_id=reality_id,
            consensus_level=consensus_level,
            participants=participants,
            consensus_data=consensus_data
        )
        
        self.consensus_states[consensus_id] = state
        
        # Update participant consensus
        for participant in participants:
            self.participant_consensus[participant][reality_id] = consensus_level
        
        return {
            "established": True,
            "consensus_id": consensus_id,
            "consensus_level": consensus_level,
            "participants": len(participants)
        }
    
    def _calculate_consensus_level(
        self,
        participants: Set[str],
        consensus_data: Dict[str, Any]
    ) -> float:
        """Calculate consensus level"""
        # Simple calculation: based on participant count and data consistency
        base_level = min(1.0, len(participants) / 10.0)  # Max at 10 participants
        
        # Data consistency factor
        consistency = 1.0 if consensus_data else 0.5
        
        return base_level * consistency
    
    def get_consensus(self, reality_id: str) -> Optional[ConsensusState]:
        """Get consensus for reality"""
        consensus_id = f"consensus_{reality_id}"
        return self.consensus_states.get(consensus_id)
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get system status"""
        return {
            "consensus_states": len(self.consensus_states),
            "total_participants": len(self.participant_consensus)
        }




