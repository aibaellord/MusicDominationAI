"""
Adaptive Learning Engine
Self-improving audio processing system.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any, Tuple, Callable
from dataclasses import dataclass, field
import logging
import json

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class ProcessingMemory:
    """Memory of a processing decision."""
    audio_features: Dict[str, float]
    parameters_used: Dict[str, Any]
    quality_before: float
    quality_after: float
    user_rating: Optional[float] = None
    timestamp: float = 0.0


@dataclass
class LearnedPattern:
    """Learned pattern from processing history."""
    condition: Dict[str, Tuple[float, float]]  # Feature -> (min, max)
    optimal_params: Dict[str, Any]
    confidence: float
    usage_count: int


@dataclass
class AdaptiveResult:
    """Result of adaptive processing."""
    audio: np.ndarray
    adapted_parameters: Dict[str, Any]
    confidence: float
    pattern_match: Optional[str]
    learning_applied: bool


class AdaptiveLearningEngine:
    """
    Adaptive Learning Engine.
    
    Self-improving processing:
    - Memory: Remember successful processing
    - Patterns: Learn from history
    - Adaptation: Improve over time
    - Personalization: Learn user preferences
    
    COMPETITIVE ADVANTAGES:
    1. Continuous Learning - Improves with use
    2. Pattern Recognition - Learn from success
    3. User Personalization - Adapt to preferences
    4. Context Awareness - Genre/style adaptation
    5. Quality Optimization - Maximize ratings
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Adaptive Learning Engine."""
        self.sr = sr
        
        # Learning storage
        self.memory: List[ProcessingMemory] = []
        self.patterns: Dict[str, LearnedPattern] = {}
        self.user_preferences: Dict[str, Dict[str, Any]] = {}
        
        # Default parameters
        self.default_params = {
            'compression_ratio': 2.5,
            'eq_bass_gain': 0.0,
            'eq_mid_gain': 0.0,
            'eq_high_gain': 0.0,
            'stereo_width': 1.0,
            'saturation': 0.05,
            'target_lufs': -14.0,
        }
        
        # Learning rate
        self.learning_rate = 0.1
        
        logger.info("AdaptiveLearningEngine initialized")
    
    def process(
        self,
        audio: np.ndarray,
        user_id: Optional[str] = None,
        mode: str = 'adaptive',
    ) -> AdaptiveResult:
        """
        Process with adaptive learning.
        
        Args:
            audio: Input audio
            user_id: Optional user identifier
            mode: 'adaptive', 'conservative', 'aggressive'
            
        Returns:
            AdaptiveResult
        """
        logger.info(f"Adaptive processing: mode={mode}")
        
        # Extract features
        features = self._extract_features(audio)
        
        # Find matching pattern
        pattern_match, pattern = self._find_matching_pattern(features)
        
        # Get adapted parameters
        if pattern:
            params = pattern.optimal_params.copy()
            confidence = pattern.confidence
            learning_applied = True
        else:
            params = self._get_base_params(user_id)
            confidence = 0.5
            learning_applied = False
        
        # Apply mode adjustments
        params = self._apply_mode_adjustments(params, mode)
        
        # Process audio
        processed = self._apply_processing(audio, params)
        
        # Record for learning
        quality_before = self._estimate_quality(audio)
        quality_after = self._estimate_quality(processed)
        
        self._record_processing(
            features=features,
            params=params,
            quality_before=quality_before,
            quality_after=quality_after,
        )
        
        logger.info(f"Adaptive processing complete: confidence={confidence:.3f}")
        
        return AdaptiveResult(
            audio=processed.astype(np.float32),
            adapted_parameters=params,
            confidence=confidence,
            pattern_match=pattern_match,
            learning_applied=learning_applied,
        )
    
    def record_feedback(
        self,
        rating: float,
        memory_index: int = -1,
    ):
        """
        Record user feedback for learning.
        
        Args:
            rating: User rating (0-1)
            memory_index: Index of processing to rate (-1 = last)
        """
        if not self.memory:
            return
        
        memory = self.memory[memory_index]
        memory.user_rating = rating
        
        # Learn from feedback
        self._learn_from_feedback(memory)
        
        logger.info(f"Recorded feedback: rating={rating:.2f}")
    
    def _extract_features(self, audio: np.ndarray) -> Dict[str, float]:
        """Extract audio features for pattern matching."""
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # RMS
        rms = np.sqrt(np.mean(audio ** 2))
        
        # Spectral features
        centroid = np.sum(freqs * fft) / (np.sum(fft) + 1e-10)
        spread = np.sqrt(np.sum(((freqs - centroid) ** 2) * fft) / (np.sum(fft) + 1e-10))
        
        # Band energies
        bass = np.mean(fft[(freqs >= 20) & (freqs < 200)])
        mid = np.mean(fft[(freqs >= 200) & (freqs < 2000)])
        high = np.mean(fft[(freqs >= 2000) & (freqs < 10000)])
        total = bass + mid + high + 1e-10
        
        # Dynamic features
        peak = np.max(np.abs(audio))
        crest = peak / (rms + 1e-10)
        
        # Zero crossing rate
        zcr = np.sum(np.abs(np.diff(np.sign(audio)))) / (2 * len(audio))
        
        return {
            'rms': float(rms),
            'peak': float(peak),
            'crest': float(crest),
            'centroid': float(centroid),
            'spread': float(spread),
            'bass_ratio': float(bass / total),
            'mid_ratio': float(mid / total),
            'high_ratio': float(high / total),
            'zcr': float(zcr),
        }
    
    def _find_matching_pattern(
        self,
        features: Dict[str, float],
    ) -> Tuple[Optional[str], Optional[LearnedPattern]]:
        """Find pattern matching current features."""
        best_match = None
        best_pattern = None
        best_score = 0.0
        
        for pattern_id, pattern in self.patterns.items():
            score = self._pattern_match_score(features, pattern)
            if score > best_score and score > 0.7:  # Threshold
                best_score = score
                best_match = pattern_id
                best_pattern = pattern
        
        return best_match, best_pattern
    
    def _pattern_match_score(
        self,
        features: Dict[str, float],
        pattern: LearnedPattern,
    ) -> float:
        """Calculate match score between features and pattern."""
        matches = 0
        total = 0
        
        for feature_name, (min_val, max_val) in pattern.condition.items():
            if feature_name in features:
                value = features[feature_name]
                if min_val <= value <= max_val:
                    matches += 1
                total += 1
        
        if total > 0:
            return matches / total * pattern.confidence
        return 0.0
    
    def _get_base_params(self, user_id: Optional[str]) -> Dict[str, Any]:
        """Get base parameters, considering user preferences."""
        params = self.default_params.copy()
        
        if user_id and user_id in self.user_preferences:
            prefs = self.user_preferences[user_id]
            for key, value in prefs.items():
                if key in params:
                    params[key] = value
        
        return params
    
    def _apply_mode_adjustments(
        self,
        params: Dict[str, Any],
        mode: str,
    ) -> Dict[str, Any]:
        """Adjust parameters based on mode."""
        adjusted = params.copy()
        
        if mode == 'conservative':
            # Less aggressive processing
            adjusted['compression_ratio'] *= 0.8
            adjusted['saturation'] *= 0.5
        elif mode == 'aggressive':
            # More aggressive processing
            adjusted['compression_ratio'] *= 1.3
            adjusted['saturation'] *= 1.5
        
        return adjusted
    
    def _apply_processing(
        self,
        audio: np.ndarray,
        params: Dict[str, Any],
    ) -> np.ndarray:
        """Apply processing with given parameters."""
        result = audio.copy()
        
        # EQ
        fft = np.fft.rfft(result)
        freqs = np.fft.rfftfreq(len(result), 1/self.sr)
        
        eq = np.ones_like(freqs, dtype=float)
        
        # Bass
        bass_gain = 10 ** (params.get('eq_bass_gain', 0) / 20)
        eq += (bass_gain - 1) * np.exp(-((freqs - 100) / 80) ** 2)
        
        # Mid
        mid_gain = 10 ** (params.get('eq_mid_gain', 0) / 20)
        eq += (mid_gain - 1) * np.exp(-((freqs - 1000) / 500) ** 2)
        
        # High
        high_gain = 10 ** (params.get('eq_high_gain', 0) / 20)
        eq += (high_gain - 1) * np.exp(-((freqs - 5000) / 2000) ** 2)
        
        result = np.fft.irfft(fft * eq, len(result))
        
        # Saturation
        sat = params.get('saturation', 0.05)
        if sat > 0:
            result = np.tanh(result * (1 + sat * 3)) / np.tanh(1 + sat * 3)
        
        # Normalization to target LUFS
        target = params.get('target_lufs', -14.0)
        rms = np.sqrt(np.mean(result ** 2))
        if rms > 0:
            current_lufs = 20 * np.log10(rms) - 0.691
            gain_db = target - current_lufs
            gain = 10 ** (gain_db / 20)
            gain = np.clip(gain, 0.25, 4.0)
            result = result * gain
        
        # Limit
        peak = np.max(np.abs(result))
        if peak > 0.95:
            result = result * 0.95 / peak
        
        return result
    
    def _estimate_quality(self, audio: np.ndarray) -> float:
        """Estimate audio quality."""
        features = self._extract_features(audio)
        
        scores = []
        
        # RMS in good range
        if 0.1 <= features['rms'] <= 0.5:
            scores.append(1.0)
        else:
            scores.append(0.5)
        
        # Crest factor (dynamics)
        if 3 <= features['crest'] <= 10:
            scores.append(1.0)
        else:
            scores.append(0.6)
        
        # Balanced spectrum
        if 0.15 <= features['bass_ratio'] <= 0.35:
            scores.append(1.0)
        else:
            scores.append(0.7)
        
        return float(np.mean(scores))
    
    def _record_processing(
        self,
        features: Dict[str, float],
        params: Dict[str, Any],
        quality_before: float,
        quality_after: float,
    ):
        """Record processing for learning."""
        import time
        
        memory = ProcessingMemory(
            audio_features=features,
            parameters_used=params,
            quality_before=quality_before,
            quality_after=quality_after,
            timestamp=time.time(),
        )
        
        self.memory.append(memory)
        
        # Limit memory size
        if len(self.memory) > 1000:
            self.memory = self.memory[-1000:]
    
    def _learn_from_feedback(self, memory: ProcessingMemory):
        """Learn from user feedback."""
        if memory.user_rating is None:
            return
        
        # Good rating = learn pattern
        if memory.user_rating >= 0.7:
            pattern_id = self._create_pattern_id(memory.audio_features)
            
            if pattern_id in self.patterns:
                # Update existing pattern
                pattern = self.patterns[pattern_id]
                pattern.usage_count += 1
                pattern.confidence = min(1.0, pattern.confidence + 0.05)
                
                # Update optimal params
                for key, value in memory.parameters_used.items():
                    if key in pattern.optimal_params:
                        old = pattern.optimal_params[key]
                        if isinstance(old, (int, float)) and isinstance(value, (int, float)):
                            pattern.optimal_params[key] = (
                                old * 0.9 + value * 0.1
                            )
            else:
                # Create new pattern
                condition = {}
                for feature, value in memory.audio_features.items():
                    margin = abs(value) * 0.2 + 0.1
                    condition[feature] = (value - margin, value + margin)
                
                self.patterns[pattern_id] = LearnedPattern(
                    condition=condition,
                    optimal_params=memory.parameters_used.copy(),
                    confidence=memory.user_rating,
                    usage_count=1,
                )
        
        # Bad rating = reduce pattern confidence
        elif memory.user_rating < 0.4:
            pattern_id = self._create_pattern_id(memory.audio_features)
            if pattern_id in self.patterns:
                self.patterns[pattern_id].confidence *= 0.9
    
    def _create_pattern_id(self, features: Dict[str, float]) -> str:
        """Create pattern ID from features."""
        # Quantize features for pattern matching
        quantized = []
        for key in sorted(features.keys()):
            value = features[key]
            q = int(value * 10)  # Quantize to 0.1 precision
            quantized.append(f"{key}:{q}")
        
        return "_".join(quantized)
    
    def save_state(self, path: str):
        """Save learning state to file."""
        state = {
            'patterns': {
                k: {
                    'condition': v.condition,
                    'optimal_params': v.optimal_params,
                    'confidence': v.confidence,
                    'usage_count': v.usage_count,
                }
                for k, v in self.patterns.items()
            },
            'user_preferences': self.user_preferences,
        }
        
        with open(path, 'w') as f:
            json.dump(state, f, indent=2)
        
        logger.info(f"Saved learning state to {path}")
    
    def load_state(self, path: str):
        """Load learning state from file."""
        try:
            with open(path, 'r') as f:
                state = json.load(f)
            
            self.patterns = {
                k: LearnedPattern(**v)
                for k, v in state.get('patterns', {}).items()
            }
            self.user_preferences = state.get('user_preferences', {})
            
            logger.info(f"Loaded learning state from {path}")
        except FileNotFoundError:
            logger.warning(f"No state file found at {path}")

