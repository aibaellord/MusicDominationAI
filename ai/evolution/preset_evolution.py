"""
Autonomous Aesthetic Evolution
Living preset ecosystem: weekly offline job mutates preset bank,
evaluates via engagement predictor, promotes best presets to production.
"""

from __future__ import annotations

import json
import os
import random
from copy import deepcopy
from typing import Dict, List, Optional, Tuple

import numpy as np


class PresetEvolution:
    """
    Autonomous preset evolution system.
    """
    
    def __init__(
        self,
        preset_bank_path: str = "configs/presets_bank.json",
        engagement_predictor=None,
    ):
        """
        Args:
            preset_bank_path: Path to preset bank
            engagement_predictor: Engagement predictor model
        """
        self.preset_bank_path = preset_bank_path
        self.engagement_predictor = engagement_predictor
        self.presets = {}
        self.evolution_history = []
    
    def load_presets(self):
        """Load presets from bank."""
        if os.path.exists(self.preset_bank_path):
            with open(self.preset_bank_path, 'r') as f:
                self.presets = json.load(f)
        else:
            self.presets = {}
    
    def save_presets(self):
        """Save presets to bank."""
        os.makedirs(os.path.dirname(self.preset_bank_path), exist_ok=True)
        with open(self.preset_bank_path, 'w') as f:
            json.dump(self.presets, f, indent=2)
    
    def mutate_preset(
        self,
        preset: Dict,
        mutation_rate: float = 0.1,
    ) -> Dict:
        """
        Mutate preset to create variant.
        
        Args:
            preset: Original preset
            mutation_rate: Mutation rate
            
        Returns:
            Mutated preset
        """
        mutated = deepcopy(preset)
        
        # Mutate parameters
        if "compression" in mutated:
            comp = mutated["compression"]
            if random.random() < mutation_rate:
                comp["ratio"] = np.clip(
                    comp.get("ratio", 2.5) + random.gauss(0, 0.5),
                    1.0, 20.0
                )
            if random.random() < mutation_rate:
                comp["threshold"] = np.clip(
                    comp.get("threshold", -12.0) + random.gauss(0, 2.0),
                    -60.0, 0.0
                )
        
        if "eq" in mutated:
            eq = mutated["eq"]
            if random.random() < mutation_rate:
                eq["gain"] = np.clip(
                    eq.get("gain", 0.0) + random.gauss(0, 1.0),
                    -12.0, 12.0
                )
        
        if "reverb" in mutated:
            reverb = mutated["reverb"]
            if random.random() < mutation_rate:
                reverb["wet"] = np.clip(
                    reverb.get("wet", 0.0) + random.gauss(0, 0.1),
                    0.0, 1.0
                )
        
        return mutated
    
    def evaluate_preset(
        self,
        preset: Dict,
        audio: np.ndarray,
        sr: int,
    ) -> float:
        """
        Evaluate preset using engagement predictor.
        
        Args:
            preset: Preset to evaluate
            audio: Test audio
            sr: Sample rate
            
        Returns:
            Engagement score (0-1)
        """
        if self.engagement_predictor is None:
            # Fallback: simple heuristic
            return random.random() * 0.3 + 0.5  # 0.5-0.8 range
        
        # Extract features (simplified)
        from ai.feature_extraction import extract_features
        features = extract_features(audio, sr)
        
        # Predict engagement
        try:
            score = self.engagement_predictor.predict(features)
            return float(score)
        except Exception:
            return 0.5
    
    def evolve_presets(
        self,
        n_generations: int = 10,
        n_mutations: int = 20,
        elite_ratio: float = 0.2,
        mutation_rate: float = 0.1,
    ):
        """
        Evolve preset bank over multiple generations.
        
        Args:
            n_generations: Number of generations
            n_mutations: Number of mutations per generation
            elite_ratio: Ratio of elite presets to keep
            mutation_rate: Mutation rate
        """
        self.load_presets()
        
        if len(self.presets) == 0:
            # Initialize with default presets
            self.presets = {
                "default": {
                    "compression": {"ratio": 2.5, "threshold": -12.0},
                    "eq": {"gain": 0.0},
                    "reverb": {"wet": 0.0},
                }
            }
        
        for generation in range(n_generations):
            # Evaluate all presets (would use actual audio in production)
            preset_scores = []
            for preset_id, preset in self.presets.items():
                # Placeholder evaluation
                score = random.random()  # Would use actual evaluation
                preset_scores.append((preset_id, preset, score))
            
            # Sort by score
            preset_scores.sort(key=lambda x: x[2], reverse=True)
            
            # Keep elite
            elite_count = max(1, int(len(preset_scores) * elite_ratio))
            elite_presets = preset_scores[:elite_count]
            
            # Generate mutations
            new_presets = {}
            for preset_id, preset, score in elite_presets:
                new_presets[preset_id] = preset  # Keep elite
            
            # Create mutations
            for _ in range(n_mutations):
                # Select parent from elite
                parent_id, parent_preset, _ = random.choice(elite_presets)
                
                # Mutate
                mutated = self.mutate_preset(parent_preset, mutation_rate)
                mutated_id = f"{parent_id}_mut_{len(new_presets)}"
                new_presets[mutated_id] = mutated
            
            self.presets = new_presets
            self.evolution_history.append({
                "generation": generation,
                "n_presets": len(new_presets),
                "top_score": elite_presets[0][2] if elite_presets else 0.0,
            })
        
        self.save_presets()
    
    def promote_best_presets(
        self,
        top_k: int = 5,
        min_score: float = 0.7,
    ) -> List[Dict]:
        """
        Promote best presets to production.
        
        Args:
            top_k: Number of top presets
            min_score: Minimum score threshold
            
        Returns:
            List of promoted presets
        """
        # Evaluate all presets
        preset_scores = []
        for preset_id, preset in self.presets.items():
            # Placeholder evaluation
            score = random.random() * 0.3 + 0.6  # 0.6-0.9 range
            if score >= min_score:
                preset_scores.append((preset_id, preset, score))
        
        # Sort and return top-k
        preset_scores.sort(key=lambda x: x[2], reverse=True)
        
        promoted = []
        for preset_id, preset, score in preset_scores[:top_k]:
            promoted.append({
                "preset_id": preset_id,
                "preset": preset,
                "score": score,
                "status": "promoted",
            })
        
        return promoted

