"""
Emotion Neural Mapper
Map audio features to actual emotion centers in the brain.

Based on neuroimaging research showing which brain regions
activate for different emotional responses to music.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass
import logging

from .fmri_interface import BrainRegion

logger = logging.getLogger(__name__)


@dataclass
class EmotionCenterActivation:
    """Activation of an emotion center."""
    center_name: str
    brain_region: BrainRegion
    activation_level: float  # 0-1
    associated_emotion: str
    confidence: float


@dataclass
class EmotionNeuralMap:
    """Complete neural map of emotional response."""
    activations: List[EmotionCenterActivation]
    primary_emotion: str
    secondary_emotions: List[str]
    valence: float  # -1 to 1
    arousal: float  # 0 to 1
    neural_coherence: float


class EmotionNeuralMapper:
    """
    Map audio features to emotion centers in the brain.
    
    Emotion centers:
    - Amygdala: Fear, anger, emotional salience
    - Nucleus Accumbens: Pleasure, reward
    - Prefrontal Cortex: Cognitive evaluation, regulation
    - Insula: Disgust, empathy, bodily awareness
    - Anterior Cingulate: Emotion regulation, conflict
    
    Based on neuroscience research on music and emotion.
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize emotion neural mapper."""
        self.sr = sr
        
        # Audio feature -> emotion center mappings
        self.feature_mappings = {
            # Low pitch, minor key -> amygdala (fear/sadness)
            'low_pitch': {
                BrainRegion.AMYGDALA: 0.4,
                BrainRegion.INSULA: 0.3,
            },
            # High pitch -> nucleus accumbens (excitement/joy)
            'high_pitch': {
                BrainRegion.NUCLEUS_ACCUMBENS: 0.4,
                BrainRegion.PREFRONTAL_CORTEX: 0.2,
            },
            # Fast tempo -> multiple regions (arousal)
            'fast_tempo': {
                BrainRegion.NUCLEUS_ACCUMBENS: 0.3,
                BrainRegion.MOTOR_CORTEX: 0.4,
                BrainRegion.AMYGDALA: 0.2,
            },
            # Slow tempo -> relaxation regions
            'slow_tempo': {
                BrainRegion.PREFRONTAL_CORTEX: 0.3,
                BrainRegion.INSULA: 0.2,
            },
            # Loud -> amygdala activation
            'loud': {
                BrainRegion.AMYGDALA: 0.5,
                BrainRegion.AUDITORY_CORTEX: 0.4,
            },
            # Soft -> prefrontal (cognitive)
            'soft': {
                BrainRegion.PREFRONTAL_CORTEX: 0.4,
                BrainRegion.INSULA: 0.2,
            },
            # Consonance -> pleasure
            'consonance': {
                BrainRegion.NUCLEUS_ACCUMBENS: 0.5,
                BrainRegion.PREFRONTAL_CORTEX: 0.3,
            },
            # Dissonance -> amygdala
            'dissonance': {
                BrainRegion.AMYGDALA: 0.5,
                BrainRegion.ANTERIOR_CINGULATE: 0.3,
            },
        }
        
        # Emotion center -> emotion mappings
        self.center_emotions = {
            BrainRegion.AMYGDALA: ['fear', 'anger', 'anxiety', 'surprise'],
            BrainRegion.NUCLEUS_ACCUMBENS: ['joy', 'pleasure', 'excitement', 'love'],
            BrainRegion.PREFRONTAL_CORTEX: ['calm', 'contemplative', 'analytical'],
            BrainRegion.INSULA: ['disgust', 'empathy', 'sadness'],
            BrainRegion.ANTERIOR_CINGULATE: ['tension', 'conflict', 'determination'],
        }
        
        logger.info("EmotionNeuralMapper initialized")
    
    def map_audio_to_emotion_centers(
        self,
        audio: np.ndarray,
    ) -> EmotionNeuralMap:
        """
        Map audio to emotion center activations.
        
        Args:
            audio: Audio signal
            
        Returns:
            EmotionNeuralMap with all center activations
        """
        # Extract audio features
        features = self._extract_emotion_features(audio)
        
        # Calculate activation for each center
        center_activations: Dict[BrainRegion, float] = {}
        
        for feature_name, value in features.items():
            if feature_name in self.feature_mappings:
                mappings = self.feature_mappings[feature_name]
                for region, weight in mappings.items():
                    if region not in center_activations:
                        center_activations[region] = 0.0
                    center_activations[region] += value * weight
        
        # Normalize activations
        max_activation = max(center_activations.values()) if center_activations else 1.0
        if max_activation > 0:
            center_activations = {r: a / max_activation for r, a in center_activations.items()}
        
        # Create activation objects
        activations = []
        for region, level in center_activations.items():
            emotions = self.center_emotions.get(region, ['neutral'])
            activation = EmotionCenterActivation(
                center_name=region.value,
                brain_region=region,
                activation_level=level,
                associated_emotion=emotions[0] if emotions else 'neutral',
                confidence=level,
            )
            activations.append(activation)
        
        # Determine primary and secondary emotions
        sorted_activations = sorted(activations, key=lambda a: a.activation_level, reverse=True)
        primary_emotion = sorted_activations[0].associated_emotion if sorted_activations else 'neutral'
        secondary_emotions = [a.associated_emotion for a in sorted_activations[1:3]]
        
        # Calculate valence and arousal
        valence = self._calculate_valence(center_activations)
        arousal = self._calculate_arousal(center_activations)
        
        # Calculate neural coherence
        coherence = self._calculate_coherence(center_activations)
        
        return EmotionNeuralMap(
            activations=activations,
            primary_emotion=primary_emotion,
            secondary_emotions=secondary_emotions,
            valence=valence,
            arousal=arousal,
            neural_coherence=coherence,
        )
    
    def optimize_for_emotion_centers(
        self,
        audio: np.ndarray,
        target_emotions: Dict[str, float],
    ) -> np.ndarray:
        """
        Optimize audio to trigger specific emotion centers.
        
        Args:
            audio: Input audio
            target_emotions: Dict of emotion_name -> target_intensity
            
        Returns:
            Optimized audio
        """
        # Map target emotions to brain regions
        target_regions: Dict[BrainRegion, float] = {}
        for emotion, intensity in target_emotions.items():
            for region, emotions in self.center_emotions.items():
                if emotion.lower() in [e.lower() for e in emotions]:
                    target_regions[region] = max(target_regions.get(region, 0), intensity)
        
        # Get current activations
        current_map = self.map_audio_to_emotion_centers(audio)
        current_activations = {a.brain_region: a.activation_level for a in current_map.activations}
        
        # Calculate needed adjustments
        adjustments = {}
        for region, target in target_regions.items():
            current = current_activations.get(region, 0)
            adjustments[region] = target - current
        
        # Apply adjustments
        optimized = audio.copy()
        
        # Nucleus accumbens (pleasure) -> increase consonance, moderate tempo
        if BrainRegion.NUCLEUS_ACCUMBENS in adjustments:
            adj = adjustments[BrainRegion.NUCLEUS_ACCUMBENS]
            if adj > 0:
                optimized = self._increase_consonance(optimized, adj * 0.3)
        
        # Amygdala (emotional salience) -> increase dynamics, dissonance
        if BrainRegion.AMYGDALA in adjustments:
            adj = adjustments[BrainRegion.AMYGDALA]
            if adj > 0:
                optimized = self._increase_dynamics(optimized, adj * 0.2)
        
        # Prefrontal (cognitive) -> moderate complexity
        if BrainRegion.PREFRONTAL_CORTEX in adjustments:
            adj = adjustments[BrainRegion.PREFRONTAL_CORTEX]
            if adj > 0:
                optimized = self._increase_complexity(optimized, adj * 0.2)
        
        return optimized.astype(np.float32)
    
    def _extract_emotion_features(self, audio: np.ndarray) -> Dict[str, float]:
        """Extract emotion-relevant audio features."""
        features = {}
        
        # RMS (loudness)
        rms = np.sqrt(np.mean(audio ** 2))
        features['loud'] = min(1.0, rms / 0.3)
        features['soft'] = 1 - features['loud']
        
        # Spectral features
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Spectral centroid (pitch)
        if np.sum(fft) > 0:
            centroid = np.sum(freqs * fft) / np.sum(fft)
            features['high_pitch'] = min(1.0, centroid / 3000)
            features['low_pitch'] = 1 - features['high_pitch']
        else:
            features['high_pitch'] = 0.5
            features['low_pitch'] = 0.5
        
        # Tempo estimation (from onset rate)
        diff = np.abs(np.diff(audio))
        onsets = diff > np.mean(diff) + 2 * np.std(diff)
        onset_rate = np.sum(onsets) / (len(audio) / self.sr)
        
        features['fast_tempo'] = min(1.0, onset_rate / 15)
        features['slow_tempo'] = 1 - features['fast_tempo']
        
        # Spectral flatness (consonance/dissonance)
        if len(fft) > 0:
            geometric_mean = np.exp(np.mean(np.log(fft + 1e-10)))
            arithmetic_mean = np.mean(fft)
            flatness = geometric_mean / (arithmetic_mean + 1e-10)
            features['dissonance'] = flatness
            features['consonance'] = 1 - flatness
        else:
            features['dissonance'] = 0.5
            features['consonance'] = 0.5
        
        return features
    
    def _calculate_valence(self, activations: Dict[BrainRegion, float]) -> float:
        """Calculate valence from activations."""
        positive = activations.get(BrainRegion.NUCLEUS_ACCUMBENS, 0) * 0.6
        positive += activations.get(BrainRegion.PREFRONTAL_CORTEX, 0) * 0.3
        
        negative = activations.get(BrainRegion.AMYGDALA, 0) * 0.4
        negative += activations.get(BrainRegion.INSULA, 0) * 0.3
        
        return np.clip(positive - negative, -1, 1)
    
    def _calculate_arousal(self, activations: Dict[BrainRegion, float]) -> float:
        """Calculate arousal from activations."""
        arousal = activations.get(BrainRegion.AMYGDALA, 0) * 0.4
        arousal += activations.get(BrainRegion.NUCLEUS_ACCUMBENS, 0) * 0.3
        arousal += activations.get(BrainRegion.MOTOR_CORTEX, 0) * 0.3
        
        return np.clip(arousal, 0, 1)
    
    def _calculate_coherence(self, activations: Dict[BrainRegion, float]) -> float:
        """Calculate neural coherence."""
        values = list(activations.values())
        if len(values) < 2:
            return 1.0
        
        # Low variance = high coherence
        variance = np.var(values)
        coherence = 1 - min(1.0, variance * 4)
        
        return coherence
    
    def _increase_consonance(self, audio: np.ndarray, amount: float) -> np.ndarray:
        """Increase consonance in audio."""
        # Soft saturation adds even harmonics
        return np.tanh(audio * (1 + amount * 0.5)) / np.tanh(1 + amount * 0.5)
    
    def _increase_dynamics(self, audio: np.ndarray, amount: float) -> np.ndarray:
        """Increase dynamic range."""
        threshold = 0.3
        ratio = 1 + amount
        above = np.abs(audio) > threshold
        expanded = audio.copy()
        expanded[above] = np.sign(audio[above]) * (
            threshold + (np.abs(audio[above]) - threshold) * ratio
        )
        return np.clip(expanded, -1, 1)
    
    def _increase_complexity(self, audio: np.ndarray, amount: float) -> np.ndarray:
        """Increase spectral complexity."""
        fft = np.fft.rfft(audio)
        
        # Add subtle harmonics
        for harmonic in [2, 3, 5]:
            n = len(fft)
            shifted = np.zeros(n, dtype=complex)
            shifted[:n//harmonic] = fft[::harmonic][:n//harmonic] * amount * 0.1
            fft += shifted
        
        return np.fft.irfft(fft, len(audio))
    
    def predict_amygdala(self, features: Dict[str, float]) -> float:
        """Predict amygdala activation."""
        activation = 0.0
        activation += features.get('loud', 0) * 0.4
        activation += features.get('dissonance', 0) * 0.3
        activation += features.get('fast_tempo', 0) * 0.2
        return min(1.0, activation)
    
    def predict_nucleus_accumbens(self, features: Dict[str, float]) -> float:
        """Predict nucleus accumbens activation."""
        activation = 0.0
        activation += features.get('consonance', 0) * 0.4
        activation += features.get('high_pitch', 0) * 0.3
        activation += (1 - abs(features.get('fast_tempo', 0.5) - 0.5)) * 0.2
        return min(1.0, activation)
    
    def predict_prefrontal(self, features: Dict[str, float]) -> float:
        """Predict prefrontal cortex activation."""
        activation = 0.0
        activation += features.get('soft', 0) * 0.3
        activation += features.get('slow_tempo', 0) * 0.3
        activation += features.get('consonance', 0) * 0.2
        return min(1.0, activation)
    
    def predict_insula(self, features: Dict[str, float]) -> float:
        """Predict insula activation."""
        activation = 0.0
        activation += features.get('low_pitch', 0) * 0.4
        activation += features.get('dissonance', 0) * 0.3
        activation += features.get('soft', 0) * 0.2
        return min(1.0, activation)

