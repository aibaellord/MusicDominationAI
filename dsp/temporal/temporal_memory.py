"""
Temporal Memory
Remember and predict across timelines.

Maintains memory of temporal patterns for optimal processing.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
from collections import deque
import logging

logger = logging.getLogger(__name__)


@dataclass
class TemporalPattern:
    """A temporal pattern in audio."""
    pattern_id: str
    waveform: np.ndarray
    duration_samples: int
    frequency_content: np.ndarray
    phase_signature: np.ndarray
    quality_score: float
    occurrence_count: int = 1


@dataclass
class TemporalPrediction:
    """Prediction of future temporal content."""
    predicted_waveform: np.ndarray
    confidence: float
    based_on_patterns: List[str]
    prediction_horizon: int  # samples


class TemporalMemory:
    """
    Maintain temporal memory for pattern recognition and prediction.
    
    Capabilities:
    - Remember temporal patterns
    - Recognize recurring patterns
    - Predict future content
    - Optimize based on historical patterns
    """
    
    def __init__(self, sr: int = 44100, max_patterns: int = 1000):
        """
        Initialize Temporal Memory.
        
        Args:
            sr: Sample rate
            max_patterns: Maximum patterns to store
        """
        self.sr = sr
        self.max_patterns = max_patterns
        
        # Pattern storage
        self.patterns: Dict[str, TemporalPattern] = {}
        self.pattern_queue: deque = deque(maxlen=max_patterns)
        
        # Short-term memory (recent audio)
        self.short_term_memory: deque = deque(maxlen=int(sr * 10))  # 10 seconds
        
        # Pattern counter
        self.pattern_counter = 0
        
        logger.info(f"TemporalMemory initialized: max_patterns={max_patterns}")
    
    def remember(self, audio: np.ndarray):
        """
        Remember audio segment.
        
        Args:
            audio: Audio to remember
        """
        # Add to short-term memory
        self.short_term_memory.extend(audio)
        
        # Extract and store patterns
        patterns = self._extract_patterns(audio)
        
        for pattern in patterns:
            self._store_pattern(pattern)
    
    def recall(
        self,
        query: np.ndarray,
        top_k: int = 5,
    ) -> List[TemporalPattern]:
        """
        Recall similar patterns.
        
        Args:
            query: Query waveform
            top_k: Number of patterns to return
            
        Returns:
            List of similar patterns
        """
        if not self.patterns:
            return []
        
        # Calculate similarity to stored patterns
        similarities = []
        for pattern_id, pattern in self.patterns.items():
            similarity = self._calculate_similarity(query, pattern.waveform)
            similarities.append((pattern, similarity))
        
        # Sort by similarity
        similarities.sort(key=lambda x: x[1], reverse=True)
        
        return [p for p, _ in similarities[:top_k]]
    
    def predict(
        self,
        context: np.ndarray,
        horizon_samples: int = 1024,
    ) -> TemporalPrediction:
        """
        Predict future content based on context.
        
        Args:
            context: Recent audio context
            horizon_samples: How far ahead to predict
            
        Returns:
            TemporalPrediction with predicted waveform
        """
        # Find matching patterns
        matches = self.recall(context[-1024:] if len(context) > 1024 else context, top_k=5)
        
        if not matches:
            # No patterns, predict silence with some noise
            return TemporalPrediction(
                predicted_waveform=np.random.randn(horizon_samples) * 0.01,
                confidence=0.0,
                based_on_patterns=[],
                prediction_horizon=horizon_samples,
            )
        
        # Weighted prediction from matches
        prediction = np.zeros(horizon_samples)
        total_weight = 0.0
        pattern_ids = []
        
        for match in matches:
            weight = match.quality_score * match.occurrence_count
            
            # Use pattern's waveform for prediction
            if len(match.waveform) >= horizon_samples:
                prediction += weight * match.waveform[:horizon_samples]
            else:
                # Repeat pattern
                repeats = (horizon_samples // len(match.waveform)) + 1
                tiled = np.tile(match.waveform, repeats)[:horizon_samples]
                prediction += weight * tiled
            
            total_weight += weight
            pattern_ids.append(match.pattern_id)
        
        if total_weight > 0:
            prediction /= total_weight
        
        # Calculate confidence
        confidence = min(1.0, total_weight / len(matches)) if matches else 0.0
        
        return TemporalPrediction(
            predicted_waveform=prediction.astype(np.float32),
            confidence=confidence,
            based_on_patterns=pattern_ids,
            prediction_horizon=horizon_samples,
        )
    
    def get_optimal_processing(
        self,
        audio: np.ndarray,
    ) -> Dict[str, float]:
        """
        Get optimal processing parameters based on memory.
        
        Args:
            audio: Audio to process
            
        Returns:
            Recommended processing parameters
        """
        # Find similar patterns with high quality
        matches = self.recall(audio, top_k=10)
        
        if not matches:
            return {}
        
        # Average quality of matches
        avg_quality = np.mean([m.quality_score for m in matches])
        
        # Recommend parameters based on successful patterns
        params = {
            'enhancement_strength': 0.5 + 0.5 * avg_quality,
            'coherence_target': avg_quality,
            'dynamics_expansion': 1.0 + 0.5 * avg_quality,
        }
        
        return params
    
    def _extract_patterns(
        self,
        audio: np.ndarray,
        pattern_size: int = 1024,
    ) -> List[TemporalPattern]:
        """Extract temporal patterns from audio."""
        patterns = []
        
        hop_size = pattern_size // 2
        
        for start in range(0, len(audio) - pattern_size, hop_size):
            segment = audio[start:start + pattern_size]
            
            # Calculate pattern features
            fft = np.fft.rfft(segment)
            frequency_content = np.abs(fft)
            phase_signature = np.angle(fft)
            
            # Calculate quality
            quality = self._calculate_pattern_quality(segment)
            
            self.pattern_counter += 1
            pattern = TemporalPattern(
                pattern_id=f"pattern_{self.pattern_counter}",
                waveform=segment.copy(),
                duration_samples=pattern_size,
                frequency_content=frequency_content,
                phase_signature=phase_signature,
                quality_score=quality,
            )
            
            patterns.append(pattern)
        
        return patterns
    
    def _store_pattern(self, pattern: TemporalPattern):
        """Store pattern in memory."""
        # Check for similar existing pattern
        similar = self.recall(pattern.waveform, top_k=1)
        
        if similar and self._calculate_similarity(pattern.waveform, similar[0].waveform) > 0.9:
            # Update existing pattern
            similar[0].occurrence_count += 1
            similar[0].quality_score = max(similar[0].quality_score, pattern.quality_score)
        else:
            # Store new pattern
            self.patterns[pattern.pattern_id] = pattern
            self.pattern_queue.append(pattern.pattern_id)
            
            # Remove oldest if over limit
            while len(self.patterns) > self.max_patterns:
                oldest_id = self.pattern_queue.popleft()
                if oldest_id in self.patterns:
                    del self.patterns[oldest_id]
    
    def _calculate_similarity(
        self,
        waveform1: np.ndarray,
        waveform2: np.ndarray,
    ) -> float:
        """Calculate similarity between waveforms."""
        min_len = min(len(waveform1), len(waveform2))
        if min_len == 0:
            return 0.0
        
        w1 = waveform1[:min_len]
        w2 = waveform2[:min_len]
        
        # Correlation-based similarity
        correlation = np.corrcoef(w1, w2)[0, 1]
        
        if np.isnan(correlation):
            return 0.0
        
        return (correlation + 1) / 2  # Map from [-1, 1] to [0, 1]
    
    def _calculate_pattern_quality(self, segment: np.ndarray) -> float:
        """Calculate quality score for a pattern."""
        if len(segment) == 0:
            return 0.0
        
        # RMS level (should be reasonable)
        rms = np.sqrt(np.mean(segment ** 2))
        rms_score = min(1.0, rms / 0.1) if rms > 0.01 else 0.5
        
        # Peak level (should not clip)
        peak = np.max(np.abs(segment))
        peak_score = 1.0 if peak < 0.95 else max(0, 1 - (peak - 0.95) * 10)
        
        # Spectral richness
        fft = np.abs(np.fft.rfft(segment))
        spectral_richness = np.std(fft) / (np.mean(fft) + 1e-10)
        richness_score = min(1.0, spectral_richness)
        
        return (rms_score + peak_score + richness_score) / 3
    
    def clear(self):
        """Clear all memory."""
        self.patterns.clear()
        self.pattern_queue.clear()
        self.short_term_memory.clear()
        logger.info("Temporal memory cleared")
    
    def get_memory_stats(self) -> Dict[str, Any]:
        """Get memory statistics."""
        return {
            'num_patterns': len(self.patterns),
            'short_term_samples': len(self.short_term_memory),
            'max_patterns': self.max_patterns,
            'avg_pattern_quality': np.mean([p.quality_score for p in self.patterns.values()]) if self.patterns else 0.0,
            'total_occurrences': sum(p.occurrence_count for p in self.patterns.values()),
        }

