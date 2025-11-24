"""
Causality Manipulation Engine
Modify cause-effect relationships to achieve desired outcomes.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Set, Tuple
import logging
import asyncio
from datetime import datetime
from dataclasses import dataclass, field
from collections import defaultdict
import networkx as nx

logger = logging.getLogger(__name__)


@dataclass
class CausalityNode:
    """Node in causality graph"""
    node_id: str
    event_type: str
    timestamp: datetime
    data: Dict[str, Any]
    causes: List[str] = field(default_factory=list)
    effects: List[str] = field(default_factory=list)
    probability: float = 1.0
    locked: bool = False


@dataclass
class CausalityEdge:
    """Edge in causality graph"""
    source_id: str
    target_id: str
    strength: float = 1.0
    type: str = "direct"
    conditions: Dict[str, Any] = field(default_factory=dict)


@dataclass
class CausalityManipulation:
    """Causality manipulation operation"""
    manipulation_id: str
    target_node: str
    manipulation_type: str
    parameters: Dict[str, Any]
    expected_effects: Dict[str, Any] = field(default_factory=dict)
    risk_assessment: Dict[str, float] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)
    status: str = "pending"


class CausalityManipulationEngine:
    """
    Engine for manipulating cause-effect relationships.
    
    Capabilities:
    - Modify causality chains
    - Break or create causal links
    - Redirect causality flows
    - Amplify or dampen causal effects
    - Detect and exploit causality violations
    """
    
    def __init__(self, enable_violations: bool = True):
        """
        Initialize Causality Manipulation Engine
        
        Args:
            enable_violations: Allow causality violations
        """
        self.enable_violations = enable_violations
        
        # Causality graph
        self.graph = nx.DiGraph()
        self.nodes: Dict[str, CausalityNode] = {}
        self.edges: Dict[Tuple[str, str], CausalityEdge] = {}
        
        # Manipulation history
        self.manipulations: Dict[str, CausalityManipulation] = {}
        
        # Violation tracking
        self.violations: List[Dict[str, Any]] = []
        self.violation_exploits: List[Dict[str, Any]] = []
        
        logger.info("Causality Manipulation Engine initialized")
    
    async def add_causality_node(
        self,
        node_id: str,
        event_type: str,
        timestamp: datetime,
        data: Dict[str, Any]
    ) -> CausalityNode:
        """
        Add node to causality graph
        
        Args:
            node_id: Unique node identifier
            event_type: Type of event
            timestamp: When event occurred
            data: Event data
            
        Returns:
            Created node
        """
        node = CausalityNode(
            node_id=node_id,
            event_type=event_type,
            timestamp=timestamp,
            data=data
        )
        
        self.nodes[node_id] = node
        self.graph.add_node(node_id, **data)
        
        logger.info(f"Added causality node {node_id}")
        return node
    
    async def add_causality_edge(
        self,
        source_id: str,
        target_id: str,
        strength: float = 1.0,
        edge_type: str = "direct",
        conditions: Optional[Dict[str, Any]] = None
    ) -> CausalityEdge:
        """
        Add edge to causality graph
        
        Args:
            source_id: Source node ID
            target_id: Target node ID
            strength: Causal strength (0-1)
            edge_type: Type of causal relationship
            conditions: Conditions for causality
            
        Returns:
            Created edge
        """
        if source_id not in self.nodes:
            raise ValueError(f"Source node {source_id} not found")
        if target_id not in self.nodes:
            raise ValueError(f"Target node {target_id} not found")
        
        edge = CausalityEdge(
            source_id=source_id,
            target_id=target_id,
            strength=strength,
            type=edge_type,
            conditions=conditions or {}
        )
        
        self.edges[(source_id, target_id)] = edge
        self.graph.add_edge(source_id, target_id, weight=strength, type=edge_type)
        
        # Update node relationships
        self.nodes[source_id].effects.append(target_id)
        self.nodes[target_id].causes.append(source_id)
        
        logger.info(f"Added causality edge {source_id} -> {target_id}")
        return edge
    
    async def manipulate_causality(
        self,
        manipulation: CausalityManipulation
    ) -> Dict[str, Any]:
        """
        Manipulate causality
        
        Args:
            manipulation: Manipulation operation
            
        Returns:
            Manipulation result
        """
        self.manipulations[manipulation.manipulation_id] = manipulation
        
        if manipulation.target_node not in self.nodes:
            raise ValueError(f"Target node {manipulation.target_node} not found")
        
        target_node = self.nodes[manipulation.target_node]
        
        result = {}
        
        if manipulation.manipulation_type == "break_link":
            result = await self._break_causal_link(manipulation)
        elif manipulation.manipulation_type == "create_link":
            result = await self._create_causal_link(manipulation)
        elif manipulation.manipulation_type == "redirect":
            result = await self._redirect_causality(manipulation)
        elif manipulation.manipulation_type == "amplify":
            result = await self._amplify_causality(manipulation)
        elif manipulation.manipulation_type == "dampen":
            result = await self._dampen_causality(manipulation)
        elif manipulation.manipulation_type == "invert":
            result = await self._invert_causality(manipulation)
        else:
            raise ValueError(f"Unknown manipulation type: {manipulation.manipulation_type}")
        
        manipulation.status = "completed"
        
        # Check for violations
        if self.enable_violations:
            violations = await self._detect_violations(manipulation)
            if violations:
                self.violations.extend(violations)
                # Exploit violations if possible
                exploits = await self._exploit_violations(violations)
                if exploits:
                    self.violation_exploits.extend(exploits)
        
        logger.info(f"Executed causality manipulation {manipulation.manipulation_id}")
        return result
    
    async def _break_causal_link(
        self,
        manipulation: CausalityManipulation
    ) -> Dict[str, Any]:
        """Break a causal link"""
        source_id = manipulation.parameters.get("source_id")
        target_id = manipulation.parameters.get("target_id", manipulation.target_node)
        
        if (source_id, target_id) in self.edges:
            edge = self.edges.pop((source_id, target_id))
            self.graph.remove_edge(source_id, target_id)
            
            # Update node relationships
            if target_id in self.nodes[source_id].effects:
                self.nodes[source_id].effects.remove(target_id)
            if source_id in self.nodes[target_id].causes:
                self.nodes[target_id].causes.remove(source_id)
            
            return {
                "broken": True,
                "edge": (source_id, target_id),
                "original_strength": edge.strength
            }
        
        return {"broken": False, "edge": (source_id, target_id)}
    
    async def _create_causal_link(
        self,
        manipulation: CausalityManipulation
    ) -> Dict[str, Any]:
        """Create a new causal link"""
        source_id = manipulation.parameters.get("source_id")
        target_id = manipulation.parameters.get("target_id", manipulation.target_node)
        strength = manipulation.parameters.get("strength", 1.0)
        
        edge = await self.add_causality_edge(
            source_id=source_id,
            target_id=target_id,
            strength=strength
        )
        
        return {
            "created": True,
            "edge": (source_id, target_id),
            "strength": strength
        }
    
    async def _redirect_causality(
        self,
        manipulation: CausalityManipulation
    ) -> Dict[str, Any]:
        """Redirect causality flow"""
        old_target = manipulation.parameters.get("old_target")
        new_target = manipulation.parameters.get("new_target")
        
        # Break old link
        if (manipulation.target_node, old_target) in self.edges:
            await self._break_causal_link(
                CausalityManipulation(
                    manipulation_id=f"redirect_break_{manipulation.manipulation_id}",
                    target_node=manipulation.target_node,
                    manipulation_type="break_link",
                    parameters={
                        "source_id": manipulation.target_node,
                        "target_id": old_target
                    }
                )
            )
        
        # Create new link
        await self._create_causal_link(
            CausalityManipulation(
                manipulation_id=f"redirect_create_{manipulation.manipulation_id}",
                target_node=manipulation.target_node,
                manipulation_type="create_link",
                parameters={
                    "source_id": manipulation.target_node,
                    "target_id": new_target,
                    "strength": manipulation.parameters.get("strength", 1.0)
                }
            )
        )
        
        return {
            "redirected": True,
            "from": old_target,
            "to": new_target
        }
    
    async def _amplify_causality(
        self,
        manipulation: CausalityManipulation
    ) -> Dict[str, Any]:
        """Amplify causal effect"""
        target_id = manipulation.parameters.get("target_id", manipulation.target_node)
        amplification = manipulation.parameters.get("amplification", 2.0)
        
        # Find all edges to target
        incoming_edges = [
            (source, target, edge)
            for (source, target), edge in self.edges.items()
            if target == target_id
        ]
        
        amplified = []
        for source, target, edge in incoming_edges:
            new_strength = min(1.0, edge.strength * amplification)
            edge.strength = new_strength
            self.graph[source][target]["weight"] = new_strength
            amplified.append((source, target, new_strength))
        
        return {
            "amplified": True,
            "target": target_id,
            "amplification": amplification,
            "edges": amplified
        }
    
    async def _dampen_causality(
        self,
        manipulation: CausalityManipulation
    ) -> Dict[str, Any]:
        """Dampen causal effect"""
        target_id = manipulation.parameters.get("target_id", manipulation.target_node)
        dampening = manipulation.parameters.get("dampening", 0.5)
        
        # Find all edges to target
        incoming_edges = [
            (source, target, edge)
            for (source, target), edge in self.edges.items()
            if target == target_id
        ]
        
        dampened = []
        for source, target, edge in incoming_edges:
            new_strength = max(0.0, edge.strength * dampening)
            edge.strength = new_strength
            self.graph[source][target]["weight"] = new_strength
            dampened.append((source, target, new_strength))
        
        return {
            "dampened": True,
            "target": target_id,
            "dampening": dampening,
            "edges": dampened
        }
    
    async def _invert_causality(
        self,
        manipulation: CausalityManipulation
    ) -> Dict[str, Any]:
        """Invert causality direction"""
        source_id = manipulation.parameters.get("source_id", manipulation.target_node)
        target_id = manipulation.parameters.get("target_id")
        
        if not target_id:
            raise ValueError("target_id required for invert operation")
        
        # Break existing link
        if (source_id, target_id) in self.edges:
            await self._break_causal_link(
                CausalityManipulation(
                    manipulation_id=f"invert_break_{manipulation.manipulation_id}",
                    target_node=source_id,
                    manipulation_type="break_link",
                    parameters={
                        "source_id": source_id,
                        "target_id": target_id
                    }
                )
            )
        
        # Create inverted link
        await self._create_causal_link(
            CausalityManipulation(
                manipulation_id=f"invert_create_{manipulation.manipulation_id}",
                target_node=target_id,
                manipulation_type="create_link",
                parameters={
                    "source_id": target_id,
                    "target_id": source_id,
                    "strength": manipulation.parameters.get("strength", 1.0)
                }
            )
        )
        
        return {
            "inverted": True,
            "original": (source_id, target_id),
            "inverted": (target_id, source_id)
        }
    
    async def _detect_violations(
        self,
        manipulation: CausalityManipulation
    ) -> List[Dict[str, Any]]:
        """Detect causality violations"""
        violations = []
        
        # Check for cycles (causality loops)
        try:
            cycles = list(nx.simple_cycles(self.graph))
            if cycles:
                violations.append({
                    "type": "causality_loop",
                    "cycles": cycles,
                    "manipulation": manipulation.manipulation_id
                })
        except Exception as e:
            logger.warning(f"Cycle detection error: {e}")
        
        # Check for impossible causality (effect before cause)
        target_node = self.nodes.get(manipulation.target_node)
        if target_node:
            for cause_id in target_node.causes:
                cause_node = self.nodes.get(cause_id)
                if cause_node and cause_node.timestamp > target_node.timestamp:
                    violations.append({
                        "type": "temporal_impossibility",
                        "effect": manipulation.target_node,
                        "cause": cause_id,
                        "effect_time": target_node.timestamp.isoformat(),
                        "cause_time": cause_node.timestamp.isoformat()
                    })
        
        return violations
    
    async def _exploit_violations(
        self,
        violations: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Exploit causality violations for advantage"""
        exploits = []
        
        for violation in violations:
            if violation["type"] == "causality_loop":
                # Exploit loop for amplification
                exploits.append({
                    "type": "loop_amplification",
                    "violation": violation,
                    "strategy": "Use loop to create self-reinforcing effects"
                })
            elif violation["type"] == "temporal_impossibility":
                # Exploit temporal impossibility
                exploits.append({
                    "type": "temporal_exploit",
                    "violation": violation,
                    "strategy": "Use temporal impossibility to break normal causality"
                })
        
        return exploits
    
    def get_causality_chain(
        self,
        start_node: str,
        end_node: str
    ) -> List[str]:
        """Get causality chain between two nodes"""
        try:
            path = nx.shortest_path(self.graph, start_node, end_node)
            return path
        except nx.NetworkXNoPath:
            return []
    
    def get_all_effects(self, node_id: str, max_depth: int = 10) -> List[str]:
        """Get all effects of a node"""
        effects = []
        
        def traverse(node: str, depth: int):
            if depth > max_depth:
                return
            
            node_obj = self.nodes.get(node)
            if node_obj:
                for effect_id in node_obj.effects:
                    if effect_id not in effects:
                        effects.append(effect_id)
                        traverse(effect_id, depth + 1)
        
        traverse(node_id, 0)
        return effects
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get system status"""
        return {
            "nodes": len(self.nodes),
            "edges": len(self.edges),
            "manipulations": len(self.manipulations),
            "violations": len(self.violations),
            "exploits": len(self.violation_exploits),
            "graph_density": nx.density(self.graph) if self.graph.number_of_nodes() > 0 else 0.0
        }




