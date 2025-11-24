"""
Self-Evolving DSP Graphs
Autonomous improvement by mutating DSP graph (order, parameters, plugin types)
using reinforcement learning. Keeps best 5% of mutations.
"""

from __future__ import annotations

import json
import random
from copy import deepcopy
from typing import Any, Dict, List, Optional, Tuple

import numpy as np


# DSP plugin types
DSP_PLUGINS = [
    "eq",
    "compressor",
    "limiter",
    "reverb",
    "delay",
    "saturation",
    "chorus",
    "phaser",
    "flanger",
    "distortion",
    "filter",
    "gate",
    "expander",
    "deesser",
    "pitch_shift",
    "time_stretch",
]

# Parameter ranges for each plugin type
PLUGIN_PARAMS = {
    "eq": {
        "freq": (20.0, 20000.0),
        "gain": (-12.0, 12.0),
        "q": (0.1, 10.0),
    },
    "compressor": {
        "threshold": (-60.0, 0.0),
        "ratio": (1.0, 20.0),
        "attack": (0.001, 0.1),
        "release": (0.01, 1.0),
    },
    "limiter": {
        "ceiling": (-3.0, 0.0),
        "release": (0.01, 0.5),
    },
    "reverb": {
        "room_size": (0.0, 1.0),
        "damping": (0.0, 1.0),
        "wet": (0.0, 1.0),
    },
    "delay": {
        "time": (0.0, 2.0),
        "feedback": (0.0, 0.95),
        "wet": (0.0, 1.0),
    },
    "saturation": {
        "drive": (0.0, 24.0),
        "tone": (0.0, 1.0),
    },
}


class DSPNode:
    """Represents a single DSP plugin in the graph."""
    
    def __init__(
        self,
        plugin_type: str,
        params: Optional[Dict[str, float]] = None,
        enabled: bool = True,
    ):
        self.plugin_type = plugin_type
        self.params = params or self._default_params(plugin_type)
        self.enabled = enabled
    
    def _default_params(self, plugin_type: str) -> Dict[str, float]:
        """Get default parameters for plugin type."""
        if plugin_type not in PLUGIN_PARAMS:
            return {}
        
        defaults = {}
        for param, (min_val, max_val) in PLUGIN_PARAMS[plugin_type].items():
            defaults[param] = (min_val + max_val) / 2.0
        return defaults
    
    def mutate(self, mutation_rate: float = 0.1) -> DSPNode:
        """Create mutated copy of this node."""
        mutated = deepcopy(self)
        
        # Mutate parameters
        if self.plugin_type in PLUGIN_PARAMS:
            for param, (min_val, max_val) in PLUGIN_PARAMS[self.plugin_type].items():
                if random.random() < mutation_rate:
                    # Random walk mutation
                    current = self.params.get(param, (min_val + max_val) / 2.0)
                    delta = (max_val - min_val) * mutation_rate * (random.random() - 0.5)
                    mutated.params[param] = np.clip(current + delta, min_val, max_val)
        
        # Sometimes toggle enabled
        if random.random() < mutation_rate * 0.5:
            mutated.enabled = not mutated.enabled
        
        return mutated
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "plugin_type": self.plugin_type,
            "params": self.params,
            "enabled": self.enabled,
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> DSPNode:
        """Create from dictionary."""
        return cls(
            plugin_type=data["plugin_type"],
            params=data.get("params", {}),
            enabled=data.get("enabled", True),
        )


class DSPGraph:
    """Represents a DSP processing graph (chain of plugins)."""
    
    def __init__(self, nodes: Optional[List[DSPNode]] = None):
        self.nodes = nodes or []
    
    def add_node(self, node: DSPNode, position: Optional[int] = None):
        """Add a node to the graph."""
        if position is None:
            self.nodes.append(node)
        else:
            self.nodes.insert(position, node)
    
    def remove_node(self, index: int):
        """Remove a node from the graph."""
        if 0 <= index < len(self.nodes):
            self.nodes.pop(index)
    
    def mutate(
        self,
        mutation_rate: float = 0.1,
        add_prob: float = 0.1,
        remove_prob: float = 0.05,
        reorder_prob: float = 0.1,
    ) -> DSPGraph:
        """
        Create mutated copy of this graph.
        
        Args:
            mutation_rate: Probability of mutating each parameter
            add_prob: Probability of adding a new node
            remove_prob: Probability of removing a node
            reorder_prob: Probability of reordering nodes
        """
        mutated = deepcopy(self)
        
        # Mutate existing nodes
        for i, node in enumerate(mutated.nodes):
            if random.random() < mutation_rate:
                mutated.nodes[i] = node.mutate(mutation_rate)
        
        # Add new node
        if random.random() < add_prob and len(mutated.nodes) < 20:  # Max 20 nodes
            plugin_type = random.choice(DSP_PLUGINS)
            new_node = DSPNode(plugin_type)
            position = random.randint(0, len(mutated.nodes))
            mutated.add_node(new_node, position)
        
        # Remove node
        if random.random() < remove_prob and len(mutated.nodes) > 1:
            index = random.randint(0, len(mutated.nodes) - 1)
            mutated.remove_node(index)
        
        # Reorder nodes
        if random.random() < reorder_prob and len(mutated.nodes) > 1:
            i, j = random.sample(range(len(mutated.nodes)), 2)
            mutated.nodes[i], mutated.nodes[j] = mutated.nodes[j], mutated.nodes[i]
        
        return mutated
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "nodes": [node.to_dict() for node in self.nodes],
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> DSPGraph:
        """Create from dictionary."""
        nodes = [DSPNode.from_dict(node_data) for node_data in data.get("nodes", [])]
        return cls(nodes=nodes)
    
    def to_json(self) -> str:
        """Convert to JSON string."""
        return json.dumps(self.to_dict(), indent=2)
    
    @classmethod
    def from_json(cls, json_str: str) -> DSPGraph:
        """Create from JSON string."""
        data = json.loads(json_str)
        return cls.from_dict(data)


class SelfEvolvingDSP:
    """
    Self-evolving DSP graph system using reinforcement learning.
    """
    
    def __init__(
        self,
        initial_graph: Optional[DSPGraph] = None,
        population_size: int = 100,
        elite_ratio: float = 0.05,  # Keep best 5%
    ):
        self.population_size = population_size
        self.elite_ratio = elite_ratio
        self.elite_count = int(population_size * elite_ratio)
        
        # Population of graphs
        if initial_graph is None:
            # Default graph: EQ -> Compressor -> Limiter
            initial_graph = DSPGraph([
                DSPNode("eq"),
                DSPNode("compressor"),
                DSPNode("limiter"),
            ])
        
        self.population = [initial_graph]
        self.scores = []  # Performance scores for each graph
        self.history = []  # History of best graphs
    
    def evaluate_graph(
        self,
        graph: DSPGraph,
        audio: np.ndarray,
        sr: int,
        target_metrics: Optional[Dict[str, float]] = None,
    ) -> float:
        """
        Evaluate a DSP graph and return score.
        
        Args:
            graph: DSP graph to evaluate
            audio: Input audio
            sr: Sample rate
            target_metrics: Target metrics (LUFS, true-peak, etc.)
            
        Returns:
            Score (higher is better)
        """
        # Simulate processing (simplified - would actually process audio)
        # Score based on:
        # - engagement_score (from engagement predictor)
        # - compute_cost (number of enabled nodes)
        # - artifacts_penalty (detected artifacts)
        
        # For now, use simplified scoring
        score = 0.0
        
        # Engagement score (placeholder - would use actual model)
        engagement_score = 0.7  # Placeholder
        
        # Compute cost (fewer nodes = lower cost)
        compute_cost = len([n for n in graph.nodes if n.enabled]) / 20.0
        
        # Artifacts penalty (placeholder - would detect clipping, distortion, etc.)
        artifacts_penalty = 0.0  # Placeholder
        
        # Reward = engagement_score - compute_cost - artifacts_penalty
        score = engagement_score - compute_cost - artifacts_penalty
        
        return score
    
    def evolve(
        self,
        audio: np.ndarray,
        sr: int,
        generations: int = 10,
        mutation_rate: float = 0.1,
    ) -> DSPGraph:
        """
        Evolve DSP graph over multiple generations.
        
        Args:
            audio: Input audio for evaluation
            sr: Sample rate
            generations: Number of generations
            mutation_rate: Mutation rate
            
        Returns:
            Best evolved graph
        """
        # Initialize population if needed
        while len(self.population) < self.population_size:
            # Create mutations of existing graphs
            parent = random.choice(self.population)
            child = parent.mutate(mutation_rate)
            self.population.append(child)
        
        for generation in range(generations):
            # Evaluate all graphs
            scores = []
            for graph in self.population:
                score = self.evaluate_graph(graph, audio, sr)
                scores.append(score)
            
            self.scores = scores
            
            # Sort by score
            sorted_indices = np.argsort(scores)[::-1]  # Descending
            
            # Keep elite
            elite_graphs = [self.population[i] for i in sorted_indices[:self.elite_count]]
            
            # Save best to history
            if len(elite_graphs) > 0:
                self.history.append(deepcopy(elite_graphs[0]))
            
            # Create new population from elite
            new_population = elite_graphs.copy()
            
            # Generate offspring
            while len(new_population) < self.population_size:
                # Select parent from elite
                parent = random.choice(elite_graphs)
                
                # Mutate to create child
                child = parent.mutate(mutation_rate)
                new_population.append(child)
            
            self.population = new_population
        
        # Return best graph
        if len(self.population) > 0:
            scores = [self.evaluate_graph(g, audio, sr) for g in self.population]
            best_idx = np.argmax(scores)
            return self.population[best_idx]
        
        return self.population[0] if self.population else DSPGraph()
    
    def get_best_graph(self) -> Optional[DSPGraph]:
        """Get the best graph from history."""
        if len(self.history) > 0:
            return self.history[-1]
        return None
    
    def save_graph(self, graph: DSPGraph, path: str):
        """Save graph to JSON file."""
        with open(path, 'w') as f:
            f.write(graph.to_json())
    
    def load_graph(self, path: str) -> DSPGraph:
        """Load graph from JSON file."""
        with open(path, 'r') as f:
            return DSPGraph.from_json(f.read())

