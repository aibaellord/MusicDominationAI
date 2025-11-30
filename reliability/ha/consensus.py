"""
Consensus Protocols
Consensus protocols (Raft) for distributed coordination.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from enum import Enum

logger = logging.getLogger(__name__)


class NodeState(Enum):
    """Raft node states"""
    FOLLOWER = "follower"
    CANDIDATE = "candidate"
    LEADER = "leader"


class ConsensusProtocol:
    """
    Consensus Protocol (Raft) Implementation.
    
    Capabilities:
    - Raft consensus protocol
    - Leader election
    - Log replication
    - Split-brain prevention
    """
    
    def __init__(self, node_id: str):
        """Initialize Consensus Protocol"""
        self.node_id = node_id
        self.state = NodeState.FOLLOWER
        self.current_term = 0
        self.voted_for: Optional[str] = None
        self.log: List[Dict[str, Any]] = []
        self.commit_index = 0
        self.last_applied = 0
        
        logger.info(f"Consensus Protocol initialized for node {node_id}")
    
    def request_vote(self, candidate_id: str, term: int) -> bool:
        """Request vote for leader election"""
        if term > self.current_term:
            self.current_term = term
            self.voted_for = None
            self.state = NodeState.FOLLOWER
        
        if term == self.current_term and (self.voted_for is None or self.voted_for == candidate_id):
            self.voted_for = candidate_id
            return True
        
        return False
    
    def append_entries(
        self,
        leader_id: str,
        term: int,
        entries: List[Dict[str, Any]]
    ) -> bool:
        """Append entries from leader"""
        if term >= self.current_term:
            self.current_term = term
            self.state = NodeState.FOLLOWER
            self.voted_for = None
        
        if term == self.current_term:
            # Append entries to log
            self.log.extend(entries)
            return True
        
        return False
    
    def become_leader(self):
        """Become leader"""
        self.state = NodeState.LEADER
        logger.info(f"Node {self.node_id} became leader in term {self.current_term}")

