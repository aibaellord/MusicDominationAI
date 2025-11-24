"""
Autonomous Knowledge Graph
Vector knowledge graph: parameters → success metrics → listener feedback.
Self-educating producer brain that learns from every render.
"""

from __future__ import annotations

import json
import os
from typing import Dict, List, Optional, Tuple

import numpy as np


class KnowledgeNode:
    """Represents a node in the knowledge graph."""
    
    def __init__(
        self,
        node_id: str,
        node_type: str,
        embedding: np.ndarray,
        metadata: Optional[Dict] = None,
    ):
        self.node_id = node_id
        self.node_type = node_type  # "parameter", "metric", "feedback", etc.
        self.embedding = embedding
        self.metadata = metadata or {}
        self.connections = []  # List of (target_id, weight) tuples
    
    def add_connection(self, target_id: str, weight: float = 1.0):
        """Add connection to another node."""
        self.connections.append((target_id, weight))
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "node_id": self.node_id,
            "node_type": self.node_type,
            "embedding": self.embedding.tolist(),
            "metadata": self.metadata,
            "connections": self.connections,
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> KnowledgeNode:
        """Create from dictionary."""
        node = cls(
            node_id=data["node_id"],
            node_type=data["node_type"],
            embedding=np.array(data["embedding"], dtype=np.float32),
            metadata=data.get("metadata", {}),
        )
        node.connections = data.get("connections", [])
        return node


class KnowledgeGraph:
    """
    Vector knowledge graph for self-educating producer brain.
    """
    
    def __init__(self, embedding_dim: int = 128):
        self.embedding_dim = embedding_dim
        self.nodes: Dict[str, KnowledgeNode] = {}
        self.relationships: List[Tuple[str, str, float]] = []  # (source, target, weight)
    
    def add_node(
        self,
        node_id: str,
        node_type: str,
        embedding: Optional[np.ndarray] = None,
        metadata: Optional[Dict] = None,
    ) -> KnowledgeNode:
        """Add node to graph."""
        if embedding is None:
            embedding = np.random.randn(self.embedding_dim).astype(np.float32)
        
        node = KnowledgeNode(node_id, node_type, embedding, metadata)
        self.nodes[node_id] = node
        return node
    
    def add_relationship(
        self,
        source_id: str,
        target_id: str,
        weight: float = 1.0,
    ):
        """Add relationship between nodes."""
        if source_id in self.nodes and target_id in self.nodes:
            self.nodes[source_id].add_connection(target_id, weight)
            self.relationships.append((source_id, target_id, weight))
    
    def query(
        self,
        query_embedding: np.ndarray,
        node_type: Optional[str] = None,
        top_k: int = 5,
    ) -> List[Tuple[str, float]]:
        """
        Query graph for similar nodes.
        
        Args:
            query_embedding: Query embedding vector
            node_type: Optional node type filter
            top_k: Number of results
            
        Returns:
            List of (node_id, similarity) tuples
        """
        similarities = []
        
        for node_id, node in self.nodes.items():
            if node_type is None or node.node_type == node_type:
                # Compute cosine similarity
                similarity = np.dot(query_embedding, node.embedding) / (
                    np.linalg.norm(query_embedding) * np.linalg.norm(node.embedding) + 1e-12
                )
                similarities.append((node_id, float(similarity)))
        
        # Sort by similarity
        similarities.sort(key=lambda x: x[1], reverse=True)
        
        return similarities[:top_k]
    
    def learn_relationship(
        self,
        parameter_config: Dict,
        success_metrics: Dict,
        listener_feedback: Optional[Dict] = None,
    ):
        """
        Learn relationship from render result.
        
        Args:
            parameter_config: Processing parameters
            success_metrics: Success metrics (engagement, quality, etc.)
            listener_feedback: Optional listener feedback
        """
        # Create embeddings
        param_embedding = self._embed_parameters(parameter_config)
        metric_embedding = self._embed_metrics(success_metrics)
        
        # Create or update nodes
        param_id = self._get_parameter_id(parameter_config)
        metric_id = self._get_metric_id(success_metrics)
        
        if param_id not in self.nodes:
            self.add_node(param_id, "parameter", param_embedding, parameter_config)
        
        if metric_id not in self.nodes:
            self.add_node(metric_id, "metric", metric_embedding, success_metrics)
        
        # Add relationship with weight based on success
        success_score = success_metrics.get("engagement_score", 0.5)
        self.add_relationship(param_id, metric_id, weight=success_score)
        
        # Add listener feedback if available
        if listener_feedback:
            feedback_id = f"feedback_{len(self.nodes)}"
            feedback_embedding = self._embed_feedback(listener_feedback)
            self.add_node(feedback_id, "feedback", feedback_embedding, listener_feedback)
            self.add_relationship(metric_id, feedback_id, weight=1.0)
    
    def _embed_parameters(self, params: Dict) -> np.ndarray:
        """Embed parameters to vector."""
        # Simple embedding (would use learned embedding in production)
        values = []
        for key in sorted(params.keys()):
            val = params[key]
            if isinstance(val, (int, float)):
                values.append(float(val))
            elif isinstance(val, list):
                values.extend([float(v) for v in val[:10]])  # Limit length
        
        # Pad or truncate to embedding_dim
        while len(values) < self.embedding_dim:
            values.append(0.0)
        values = values[:self.embedding_dim]
        
        return np.array(values, dtype=np.float32)
    
    def _embed_metrics(self, metrics: Dict) -> np.ndarray:
        """Embed metrics to vector."""
        values = []
        for key in sorted(metrics.keys()):
            val = metrics[key]
            if isinstance(val, (int, float)):
                values.append(float(val))
        
        while len(values) < self.embedding_dim:
            values.append(0.0)
        values = values[:self.embedding_dim]
        
        return np.array(values, dtype=np.float32)
    
    def _embed_feedback(self, feedback: Dict) -> np.ndarray:
        """Embed feedback to vector."""
        # Similar to metrics
        return self._embed_metrics(feedback)
    
    def _get_parameter_id(self, params: Dict) -> str:
        """Generate parameter ID."""
        # Hash parameters to create ID
        param_str = json.dumps(params, sort_keys=True)
        return f"param_{hash(param_str) % 1000000}"
    
    def _get_metric_id(self, metrics: Dict) -> str:
        """Generate metric ID."""
        metric_str = json.dumps(metrics, sort_keys=True)
        return f"metric_{hash(metric_str) % 1000000}"
    
    def get_recommendations(
        self,
        current_params: Dict,
        target_metrics: Dict,
    ) -> List[Dict]:
        """
        Get processing recommendations based on knowledge graph.
        
        Args:
            current_params: Current processing parameters
            target_metrics: Target success metrics
            
        Returns:
            List of recommended parameter configurations
        """
        # Query for similar successful parameter combinations
        param_embedding = self._embed_parameters(current_params)
        metric_embedding = self._embed_metrics(target_metrics)
        
        # Find similar metrics
        similar_metrics = self.query(metric_embedding, node_type="metric", top_k=5)
        
        recommendations = []
        for metric_id, similarity in similar_metrics:
            # Find parameters connected to this metric
            metric_node = self.nodes[metric_id]
            for param_id, weight in metric_node.connections:
                if param_id in self.nodes:
                    param_node = self.nodes[param_id]
                    if param_node.node_type == "parameter":
                        recommendations.append({
                            "parameters": param_node.metadata,
                            "expected_metrics": metric_node.metadata,
                            "confidence": float(weight * similarity),
                        })
        
        # Sort by confidence
        recommendations.sort(key=lambda x: x["confidence"], reverse=True)
        
        return recommendations[:5]
    
    def save(self, path: str):
        """Save knowledge graph to file."""
        data = {
            "embedding_dim": self.embedding_dim,
            "nodes": {node_id: node.to_dict() for node_id, node in self.nodes.items()},
            "relationships": self.relationships,
        }
        
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load(self, path: str):
        """Load knowledge graph from file."""
        if os.path.exists(path):
            with open(path, 'r') as f:
                data = json.load(f)
                self.embedding_dim = data.get("embedding_dim", 128)
                self.nodes = {
                    node_id: KnowledgeNode.from_dict(node_data)
                    for node_id, node_data in data.get("nodes", {}).items()
                }
                self.relationships = data.get("relationships", [])

