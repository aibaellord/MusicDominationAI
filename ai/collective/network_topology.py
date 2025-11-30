"""
Network Topology
Define and manage network topology for collective intelligence.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
import logging

logger = logging.getLogger(__name__)


@dataclass
class NetworkNode:
    """A node in the network."""
    node_id: str
    position: tuple  # (x, y) position in topology
    connections: List[str] = field(default_factory=list)
    weight: float = 1.0


@dataclass
class NetworkEdge:
    """An edge between nodes."""
    source: str
    target: str
    weight: float = 1.0


class NetworkTopology:
    """
    Manage network topology for collective intelligence.
    
    Topologies:
    - Fully connected
    - Ring
    - Star
    - Mesh
    - Custom
    """
    
    def __init__(self, num_nodes: int = 100):
        """Initialize network topology."""
        self.num_nodes = num_nodes
        self.nodes: Dict[str, NetworkNode] = {}
        self.edges: List[NetworkEdge] = []
        
        logger.info(f"NetworkTopology initialized with {num_nodes} nodes")
    
    def create_fully_connected(self):
        """Create fully connected topology."""
        self.nodes.clear()
        self.edges.clear()
        
        # Create nodes in circle
        for i in range(self.num_nodes):
            angle = 2 * np.pi * i / self.num_nodes
            position = (np.cos(angle), np.sin(angle))
            
            node = NetworkNode(
                node_id=f"node_{i:04d}",
                position=position,
                connections=[],
            )
            self.nodes[node.node_id] = node
        
        # Connect all to all
        node_ids = list(self.nodes.keys())
        for i, node_id in enumerate(node_ids):
            for j, other_id in enumerate(node_ids):
                if i < j:
                    self.nodes[node_id].connections.append(other_id)
                    self.nodes[other_id].connections.append(node_id)
                    
                    self.edges.append(NetworkEdge(
                        source=node_id,
                        target=other_id,
                    ))
        
        logger.info(f"Created fully connected topology: {len(self.edges)} edges")
    
    def create_ring(self):
        """Create ring topology."""
        self.nodes.clear()
        self.edges.clear()
        
        node_ids = []
        
        # Create nodes in circle
        for i in range(self.num_nodes):
            angle = 2 * np.pi * i / self.num_nodes
            position = (np.cos(angle), np.sin(angle))
            
            node = NetworkNode(
                node_id=f"node_{i:04d}",
                position=position,
                connections=[],
            )
            self.nodes[node.node_id] = node
            node_ids.append(node.node_id)
        
        # Connect in ring
        for i, node_id in enumerate(node_ids):
            next_id = node_ids[(i + 1) % len(node_ids)]
            self.nodes[node_id].connections.append(next_id)
            self.nodes[next_id].connections.append(node_id)
            
            self.edges.append(NetworkEdge(
                source=node_id,
                target=next_id,
            ))
        
        logger.info(f"Created ring topology: {len(self.edges)} edges")
    
    def create_star(self, hub_id: str = "hub"):
        """Create star topology with central hub."""
        self.nodes.clear()
        self.edges.clear()
        
        # Create hub
        hub = NetworkNode(
            node_id=hub_id,
            position=(0, 0),
            connections=[],
        )
        self.nodes[hub_id] = hub
        
        # Create spokes
        for i in range(self.num_nodes - 1):
            angle = 2 * np.pi * i / (self.num_nodes - 1)
            position = (np.cos(angle), np.sin(angle))
            
            node = NetworkNode(
                node_id=f"node_{i:04d}",
                position=position,
                connections=[hub_id],
            )
            self.nodes[node.node_id] = node
            hub.connections.append(node.node_id)
            
            self.edges.append(NetworkEdge(
                source=hub_id,
                target=node.node_id,
            ))
        
        logger.info(f"Created star topology: {len(self.edges)} edges")
    
    def create_mesh(self, grid_size: int = 10):
        """Create mesh topology."""
        self.nodes.clear()
        self.edges.clear()
        
        actual_size = min(grid_size, int(np.sqrt(self.num_nodes)))
        
        # Create grid of nodes
        node_grid = {}
        for i in range(actual_size):
            for j in range(actual_size):
                position = (i / actual_size, j / actual_size)
                node_id = f"node_{i:02d}_{j:02d}"
                
                node = NetworkNode(
                    node_id=node_id,
                    position=position,
                    connections=[],
                )
                self.nodes[node_id] = node
                node_grid[(i, j)] = node_id
        
        # Connect neighbors
        for (i, j), node_id in node_grid.items():
            neighbors = [
                (i-1, j), (i+1, j),
                (i, j-1), (i, j+1),
            ]
            
            for ni, nj in neighbors:
                if (ni, nj) in node_grid:
                    neighbor_id = node_grid[(ni, nj)]
                    if neighbor_id not in self.nodes[node_id].connections:
                        self.nodes[node_id].connections.append(neighbor_id)
                        
                        # Avoid duplicate edges
                        if not any(e.source == node_id and e.target == neighbor_id for e in self.edges):
                            if not any(e.source == neighbor_id and e.target == node_id for e in self.edges):
                                self.edges.append(NetworkEdge(
                                    source=node_id,
                                    target=neighbor_id,
                                ))
        
        logger.info(f"Created mesh topology: {len(self.edges)} edges")
    
    def get_neighbors(self, node_id: str) -> List[str]:
        """Get neighbors of a node."""
        if node_id not in self.nodes:
            return []
        return self.nodes[node_id].connections.copy()
    
    def get_path(self, source: str, target: str) -> List[str]:
        """Find shortest path between nodes (BFS)."""
        if source not in self.nodes or target not in self.nodes:
            return []
        
        visited = {source}
        queue = [[source]]
        
        while queue:
            path = queue.pop(0)
            current = path[-1]
            
            if current == target:
                return path
            
            for neighbor in self.get_neighbors(current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(path + [neighbor])
        
        return []  # No path found
    
    def get_topology_stats(self) -> Dict[str, Any]:
        """Get topology statistics."""
        if not self.nodes:
            return {'num_nodes': 0, 'num_edges': 0}
        
        degrees = [len(n.connections) for n in self.nodes.values()]
        
        return {
            'num_nodes': len(self.nodes),
            'num_edges': len(self.edges),
            'avg_degree': np.mean(degrees),
            'max_degree': max(degrees),
            'min_degree': min(degrees),
        }

