"""
Agent Orchestrator
Coordinates multiple specialized agents to propose and apply processing.
"""

from __future__ import annotations

from typing import Dict, Any, Optional

import numpy as np

from modules.agents.comp_agent import CompAgent
from modules.agents.mix_agent import MixAgent
from ai.models.source_separation import SourceSeparator


class AgentOrchestrator:
    def __init__(self):
        self.comp = CompAgent()
        self.mix = MixAgent()
        self.separator = SourceSeparator()

    def process_mix(self, stems: Dict[str, np.ndarray], sr: int, features_by_stem: Dict[str, Any]) -> Dict[str, np.ndarray]:
        """
        Balance stems and apply compression where beneficial.
        """
        balanced = self.mix.balance_levels(stems)
        processed: Dict[str, np.ndarray] = {}
        for name, y in balanced.items():
            feats = features_by_stem.get(name, {})
            # Compression for drums, vocals
            if name in ("drums", "vocals"):
                y = self.comp.process(y, sr, feats)
            # Mild EQ
            y = self.mix.apply_eq(y, sr, name)
            processed[name] = y
        return processed

    def process_mix_with_trace(self, stems: Dict[str, np.ndarray], sr: int, features_by_stem: Dict[str, Any]) -> Dict[str, Any]:
        """
        Same as process_mix but returns a trace with rationale and parameter deltas per stem.
        """
        trace: Dict[str, Any] = {"decisions": []}
        result = {}
        balanced = self.mix.balance_levels(stems)
        for name, y in balanced.items():
            before_peak = float(np.max(np.abs(y)) + 1e-8)
            feats = features_by_stem.get(name, {})
            decision = {"stem": name, "actions": []}
            if name in ("drums", "vocals"):
                decision["actions"].append({"type": "compress", "reason": "dynamic control for prominent stem"})
                y = self.comp.process(y, sr, feats)
            y = self.mix.apply_eq(y, sr, name)
            after_peak = float(np.max(np.abs(y)) + 1e-8)
            decision["metrics"] = {"peak_before": before_peak, "peak_after": after_peak}
            trace["decisions"].append(decision)
            result[name] = y
        return {"stems": result, "trace": trace}

    def separate_and_process(
        self,
        audio: np.ndarray,
        sr: int,
        features_by_stem: Optional[Dict[str, Any]] = None,
        extract_stem_features: bool = True,
    ) -> Dict[str, Any]:
        """
        Run source separation then process stems with trace.
        Optionally extracts features per stem if not provided.
        
        Args:
            audio: Input audio
            sr: Sample rate
            features_by_stem: Optional pre-computed features per stem
            extract_stem_features: If True and features_by_stem is None, extract features per stem
            
        Returns:
            Dict with "stems" (processed stems) and "trace" (decision trace)
        """
        stems = self.separator.separate(audio, sr, use_cache=True)
        
        # Extract stem features if needed
        if features_by_stem is None and extract_stem_features:
            from ai.feature_extraction import extract_stem_features
            features_by_stem = extract_stem_features(stems, sr, take_id="temp")
        
        return self.process_mix_with_trace(stems, sr, features_by_stem or {})


