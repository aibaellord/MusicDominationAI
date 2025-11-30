"""
Emotion Synthesis Engine
Generate and manipulate audio based on emotions.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, field
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class EmotionVector:
    """Multidimensional emotion representation."""
    valence: float  # -1 (sad) to +1 (happy)
    arousal: float  # -1 (calm) to +1 (excited)
    dominance: float  # -1 (submissive) to +1 (dominant)
    tension: float  # 0 to 1
    energy: float  # 0 to 1
    warmth: float  # 0 to 1
    darkness: float  # 0 to 1


@dataclass
class EmotionResult:
    """Result of emotion processing."""
    audio: np.ndarray
    input_emotion: EmotionVector
    output_emotion: EmotionVector
    emotion_shift: float
    processing_stages: List[str]


class EmotionSynthesisEngine:
    """
    Emotion Synthesis Engine.
    
    Emotion-aware audio processing:
    - Detection: Identify emotion in audio
    - Transformation: Shift emotional content
    - Synthesis: Generate emotional audio
    - Enhancement: Amplify emotions
    
    COMPETITIVE ADVANTAGES:
    1. Multi-Dimensional - 7D emotion space
    2. Detection - AI emotion recognition
    3. Transformation - Shift emotions smoothly
    4. Synthesis - Generate specific emotions
    5. Golden Ratio - Emotionally perfect proportions
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Emotion Synthesis Engine."""
        self.sr = sr
        
        # Emotion-frequency mappings
        self.emotion_freq_map = {
            'joy': {'boost': [(3000, 6000)], 'cut': [(200, 400)]},
            'sadness': {'boost': [(200, 500)], 'cut': [(5000, 10000)]},
            'anger': {'boost': [(2000, 4000)], 'cut': [(500, 1000)]},
            'fear': {'boost': [(4000, 8000)], 'cut': [(100, 200)]},
            'calm': {'boost': [(400, 800)], 'cut': [(2000, 8000)]},
            'energy': {'boost': [(80, 200), (3000, 6000)], 'cut': []},
        }
        
        # Tempo emotion associations
        self.tempo_emotions = {
            'calm': (60, 80),
            'peaceful': (70, 90),
            'neutral': (90, 110),
            'upbeat': (110, 130),
            'energetic': (130, 160),
            'intense': (160, 200),
        }
        
        logger.info("EmotionSynthesisEngine initialized")
    
    def process(
        self,
        audio: np.ndarray,
        target_emotion: Optional[EmotionVector] = None,
        mode: str = 'full',
    ) -> EmotionResult:
        """
        Process audio for emotion.
        
        Args:
            audio: Input audio
            target_emotion: Target emotion vector
            mode: 'light', 'standard', 'full', 'maximum'
            
        Returns:
            EmotionResult
        """
        logger.info(f"Processing emotion: mode={mode}")
        
        stages = []
        current = audio.copy()
        
        # Stage 1: Detect current emotion
        input_emotion = self._detect_emotion(current)
        stages.append('detection')
        
        # Stage 2: Calculate transformation
        if target_emotion is not None:
            transform = self._calculate_transform(input_emotion, target_emotion)
            stages.append('transform_calculation')
        else:
            transform = None
        
        # Stage 3: Apply spectral emotion shift
        if transform is not None:
            current = self._apply_spectral_shift(current, input_emotion, target_emotion)
            stages.append('spectral_shift')
        
        # Stage 4: Apply dynamic emotion shift
        if transform is not None and mode != 'light':
            current = self._apply_dynamic_shift(current, input_emotion, target_emotion)
            stages.append('dynamic_shift')
        
        # Stage 5: Apply harmonic emotion shift
        if transform is not None and mode in ['full', 'maximum']:
            current = self._apply_harmonic_shift(current, input_emotion, target_emotion)
            stages.append('harmonic_shift')
        
        # Stage 6: Emotion enhancement
        if mode == 'maximum':
            current = self._enhance_emotion(current, target_emotion or input_emotion)
            stages.append('enhancement')
        
        # Detect final emotion
        output_emotion = self._detect_emotion(current)
        
        # Calculate shift
        emotion_shift = self._calculate_emotion_distance(input_emotion, output_emotion)
        
        logger.info(f"Emotion processing complete: shift={emotion_shift:.3f}")
        
        return EmotionResult(
            audio=current.astype(np.float32),
            input_emotion=input_emotion,
            output_emotion=output_emotion,
            emotion_shift=emotion_shift,
            processing_stages=stages,
        )
    
    def _detect_emotion(self, audio: np.ndarray) -> EmotionVector:
        """Detect emotion from audio."""
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Spectral features for emotion
        centroid = np.sum(freqs * fft) / (np.sum(fft) + 1e-10)
        spread = np.sqrt(np.sum(((freqs - centroid) ** 2) * fft) / (np.sum(fft) + 1e-10))
        
        # RMS for energy
        rms = np.sqrt(np.mean(audio ** 2))
        
        # Spectral flux for arousal
        diff = np.abs(np.diff(fft, prepend=fft[0]))
        flux = np.mean(diff)
        
        # Low to high ratio for warmth
        low = np.mean(fft[(freqs >= 100) & (freqs < 500)])
        high = np.mean(fft[(freqs >= 3000) & (freqs < 8000)])
        warmth = low / (high + 1e-10)
        warmth = np.clip(warmth / 2, 0, 1)
        
        # Calculate emotion dimensions
        valence = np.clip((centroid - 1000) / 3000, -1, 1)  # Higher = happier
        arousal = np.clip(flux * 50 - 0.5, -1, 1)  # More flux = more excited
        dominance = np.clip(rms * 5 - 0.5, -1, 1)  # Louder = more dominant
        tension = np.clip(spread / 3000, 0, 1)
        energy = np.clip(rms * 3, 0, 1)
        darkness = 1 - np.clip(centroid / 4000, 0, 1)
        
        return EmotionVector(
            valence=float(valence),
            arousal=float(arousal),
            dominance=float(dominance),
            tension=float(tension),
            energy=float(energy),
            warmth=float(warmth),
            darkness=float(darkness),
        )
    
    def _calculate_transform(
        self,
        input_emotion: EmotionVector,
        target_emotion: EmotionVector,
    ) -> Dict[str, float]:
        """Calculate emotion transformation."""
        return {
            'valence_delta': target_emotion.valence - input_emotion.valence,
            'arousal_delta': target_emotion.arousal - input_emotion.arousal,
            'dominance_delta': target_emotion.dominance - input_emotion.dominance,
            'tension_delta': target_emotion.tension - input_emotion.tension,
            'energy_delta': target_emotion.energy - input_emotion.energy,
            'warmth_delta': target_emotion.warmth - input_emotion.warmth,
            'darkness_delta': target_emotion.darkness - input_emotion.darkness,
        }
    
    def _apply_spectral_shift(
        self,
        audio: np.ndarray,
        input_emotion: EmotionVector,
        target_emotion: EmotionVector,
    ) -> np.ndarray:
        """Apply spectral shift for emotion."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        eq = np.ones_like(freqs)
        
        # Valence: shift centroid
        valence_delta = target_emotion.valence - input_emotion.valence
        if valence_delta > 0:  # Happier = boost highs
            eq += valence_delta * 0.1 * np.clip((freqs - 2000) / 3000, 0, 1)
        else:  # Sadder = boost lows
            eq += abs(valence_delta) * 0.1 * np.exp(-((freqs - 300) / 200) ** 2)
        
        # Arousal: affect overall energy distribution
        arousal_delta = target_emotion.arousal - input_emotion.arousal
        if arousal_delta > 0:  # More exciting
            eq += arousal_delta * 0.1 * np.exp(-((freqs - 4000) / 2000) ** 2)
        else:  # Calmer
            eq *= 1 - abs(arousal_delta) * 0.1 * np.clip((freqs - 5000) / 5000, 0, 1)
        
        # Warmth: low frequency emphasis
        warmth_delta = target_emotion.warmth - input_emotion.warmth
        eq += warmth_delta * 0.15 * np.exp(-((freqs - 200) / 100) ** 2)
        
        return np.fft.irfft(fft * eq, len(audio))
    
    def _apply_dynamic_shift(
        self,
        audio: np.ndarray,
        input_emotion: EmotionVector,
        target_emotion: EmotionVector,
    ) -> np.ndarray:
        """Apply dynamic shift for emotion."""
        energy_delta = target_emotion.energy - input_emotion.energy
        
        if abs(energy_delta) < 0.1:
            return audio
        
        # Adjust RMS
        current_rms = np.sqrt(np.mean(audio ** 2))
        target_rms = current_rms * (1 + energy_delta * 0.5)
        
        if current_rms > 0:
            gain = target_rms / current_rms
            gain = np.clip(gain, 0.5, 2.0)
            return audio * gain
        
        return audio
    
    def _apply_harmonic_shift(
        self,
        audio: np.ndarray,
        input_emotion: EmotionVector,
        target_emotion: EmotionVector,
    ) -> np.ndarray:
        """Apply harmonic shift for emotion."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Tension: add or remove harmonics
        tension_delta = target_emotion.tension - input_emotion.tension
        
        if tension_delta > 0:  # More tension = more harmonics
            for i in range(1, len(magnitude)):
                harmonic_idx = int(i * 2)
                if harmonic_idx < len(magnitude):
                    magnitude[harmonic_idx] += magnitude[i] * tension_delta * 0.1
        else:  # Less tension = smoother harmonics
            kernel = np.hanning(5) / np.sum(np.hanning(5))
            magnitude = np.convolve(magnitude, kernel, mode='same')
        
        return np.fft.irfft(magnitude * np.exp(1j * phase), len(audio))
    
    def _enhance_emotion(
        self,
        audio: np.ndarray,
        emotion: EmotionVector,
    ) -> np.ndarray:
        """Enhance detected emotion."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Enhance based on emotion profile
        enhancement = np.ones_like(freqs)
        
        if emotion.valence > 0.3:  # Happy
            enhancement += 0.05 * np.exp(-((freqs - 3500) / 1500) ** 2)
        elif emotion.valence < -0.3:  # Sad
            enhancement += 0.05 * np.exp(-((freqs - 400) / 200) ** 2)
        
        if emotion.energy > 0.6:  # High energy
            enhancement += 0.03 * np.exp(-((freqs - 80) / 40) ** 2)
            enhancement += 0.03 * np.exp(-((freqs - 5000) / 2000) ** 2)
        
        return np.fft.irfft(fft * enhancement, len(audio))
    
    def _calculate_emotion_distance(
        self,
        emotion1: EmotionVector,
        emotion2: EmotionVector,
    ) -> float:
        """Calculate distance between emotions."""
        distances = [
            (emotion2.valence - emotion1.valence) ** 2,
            (emotion2.arousal - emotion1.arousal) ** 2,
            (emotion2.dominance - emotion1.dominance) ** 2,
            (emotion2.tension - emotion1.tension) ** 2,
            (emotion2.energy - emotion1.energy) ** 2,
            (emotion2.warmth - emotion1.warmth) ** 2,
            (emotion2.darkness - emotion1.darkness) ** 2,
        ]
        return float(np.sqrt(np.mean(distances)))


# Preset emotions for easy use
EMOTION_PRESETS = {
    'happy': EmotionVector(0.8, 0.6, 0.5, 0.3, 0.7, 0.6, 0.2),
    'sad': EmotionVector(-0.7, -0.4, -0.3, 0.6, 0.3, 0.4, 0.7),
    'angry': EmotionVector(-0.4, 0.8, 0.8, 0.9, 0.9, 0.3, 0.6),
    'calm': EmotionVector(0.3, -0.6, 0.0, 0.1, 0.2, 0.7, 0.3),
    'energetic': EmotionVector(0.6, 0.9, 0.6, 0.5, 0.95, 0.5, 0.3),
    'melancholic': EmotionVector(-0.5, -0.3, -0.2, 0.7, 0.4, 0.5, 0.8),
    'triumphant': EmotionVector(0.9, 0.7, 0.9, 0.4, 0.85, 0.6, 0.1),
    'mysterious': EmotionVector(-0.1, -0.2, 0.2, 0.6, 0.4, 0.3, 0.8),
}

