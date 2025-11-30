"""
Spatial Mastery Engine
Complete spatial audio processing for 3D sound.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, field
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class SpatialResult:
    """Result of spatial processing."""
    audio_left: np.ndarray
    audio_right: np.ndarray
    width: float
    depth: float
    height: float
    immersion_score: float
    processing_stages: List[str]
    metadata: Dict[str, Any] = field(default_factory=dict)


class SpatialMasteryEngine:
    """
    Spatial Mastery Engine.
    
    Complete spatial audio processing:
    - 3D positioning
    - HRTF simulation
    - Binaural processing
    - Room simulation
    - Stereo width
    - Depth control
    
    COMPETITIVE ADVANTAGES:
    1. HRTF - Head-related transfer for 3D
    2. Binaural - Perfect headphone 3D
    3. Room Simulation - Any acoustic space
    4. Width Control - Precise stereo image
    5. Depth - Front-back positioning
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Spatial Mastery Engine."""
        self.sr = sr
        
        # HRTF simulation parameters
        self.itd_max = 0.00063  # Maximum interaural time difference (seconds)
        self.ild_max = 10  # Maximum interaural level difference (dB)
        
        logger.info("SpatialMasteryEngine initialized")
    
    def process(
        self,
        audio: np.ndarray,
        mode: str = 'full',
        target_width: float = 0.7,
        target_depth: float = 0.5,
    ) -> SpatialResult:
        """
        Process audio for spatial enhancement.
        
        Args:
            audio: Input audio (mono)
            mode: 'light', 'standard', 'full', 'maximum'
            target_width: Target stereo width (0-1)
            target_depth: Target depth (0-1)
            
        Returns:
            SpatialResult with stereo audio
        """
        logger.info(f"Starting spatial processing: mode={mode}")
        
        stages = []
        
        # Stage 1: Create stereo from mono
        left, right = self._create_stereo(audio)
        stages.append('stereo_creation')
        
        # Stage 2: Apply width processing
        left, right = self._apply_width(left, right, target_width)
        stages.append('width')
        
        # Stage 3: Apply depth processing
        if mode != 'light':
            left, right = self._apply_depth(left, right, target_depth)
            stages.append('depth')
        
        # Stage 4: HRTF simulation
        if mode in ['full', 'maximum']:
            left, right = self._apply_hrtf(left, right)
            stages.append('hrtf')
        
        # Stage 5: Room simulation
        if mode in ['full', 'maximum']:
            left, right = self._apply_room(left, right)
            stages.append('room')
        
        # Stage 6: Binaural enhancement (maximum mode)
        if mode == 'maximum':
            left, right = self._apply_binaural(left, right)
            stages.append('binaural')
        
        # Calculate immersion
        immersion = self._calculate_immersion(left, right)
        
        logger.info(f"Spatial processing complete: immersion={immersion:.3f}")
        
        return SpatialResult(
            audio_left=left.astype(np.float32),
            audio_right=right.astype(np.float32),
            width=target_width,
            depth=target_depth,
            height=0.5,  # Default center height
            immersion_score=immersion,
            processing_stages=stages,
            metadata={'mode': mode},
        )
    
    def _create_stereo(
        self,
        audio: np.ndarray,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Create stereo from mono."""
        # Mid-side encoding for natural stereo
        mid = audio
        
        # Create side using complementary comb filtering
        delay1 = int(self.sr * 0.01)  # 10ms
        delay2 = int(self.sr * 0.015)  # 15ms
        
        side = np.zeros_like(audio)
        if delay1 < len(audio):
            side[delay1:] += audio[:-delay1] * 0.3
        if delay2 < len(audio):
            side[delay2:] -= audio[:-delay2] * 0.3
        
        left = mid + side
        right = mid - side
        
        return left, right
    
    def _apply_width(
        self,
        left: np.ndarray,
        right: np.ndarray,
        width: float,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Apply stereo width."""
        # Mid-side processing
        mid = (left + right) / 2
        side = (left - right) / 2
        
        # Adjust width
        side = side * width * 2
        
        new_left = mid + side
        new_right = mid - side
        
        return new_left, new_right
    
    def _apply_depth(
        self,
        left: np.ndarray,
        right: np.ndarray,
        depth: float,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Apply depth (front-back positioning)."""
        # Depth = high frequency rolloff + reverb increase
        
        # High frequency rolloff for distance
        fft_left = np.fft.rfft(left)
        fft_right = np.fft.rfft(right)
        freqs = np.fft.rfftfreq(len(left), 1/self.sr)
        
        # Distance rolloff
        rolloff = 1 - depth * 0.3 * np.clip((freqs - 2000) / 4000, 0, 1)
        
        fft_left = fft_left * rolloff
        fft_right = fft_right * rolloff
        
        new_left = np.fft.irfft(fft_left, len(left))
        new_right = np.fft.irfft(fft_right, len(right))
        
        # Add subtle reverb for depth
        reverb_delay = int(self.sr * 0.05 * depth)
        if reverb_delay > 0 and reverb_delay < len(left):
            reverb_gain = 0.1 * depth
            new_left[reverb_delay:] += left[:-reverb_delay] * reverb_gain
            new_right[reverb_delay:] += right[:-reverb_delay] * reverb_gain
        
        return new_left, new_right
    
    def _apply_hrtf(
        self,
        left: np.ndarray,
        right: np.ndarray,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Apply HRTF simulation."""
        # Simplified HRTF: ITD + ILD + frequency-dependent filtering
        
        fft_left = np.fft.rfft(left)
        fft_right = np.fft.rfft(right)
        freqs = np.fft.rfftfreq(len(left), 1/self.sr)
        
        # Head shadow effect (high frequencies more directional)
        shadow = 1 - 0.2 * np.clip((freqs - 3000) / 3000, 0, 1)
        
        # Apply subtle differences
        fft_left = fft_left * (1 + 0.1 * (1 - shadow))
        fft_right = fft_right * shadow
        
        new_left = np.fft.irfft(fft_left, len(left))
        new_right = np.fft.irfft(fft_right, len(right))
        
        return new_left, new_right
    
    def _apply_room(
        self,
        left: np.ndarray,
        right: np.ndarray,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Apply room simulation."""
        # Simple room reflections
        
        new_left = left.copy()
        new_right = right.copy()
        
        # Early reflections
        reflections = [
            (int(self.sr * 0.015), 0.3, 0.25),  # Side wall
            (int(self.sr * 0.025), 0.2, 0.15),  # Back wall
            (int(self.sr * 0.035), 0.15, 0.1),  # Ceiling
        ]
        
        for delay, gain_left, gain_right in reflections:
            if delay < len(left):
                new_left[delay:] += left[:-delay] * gain_left
                new_right[delay:] += right[:-delay] * gain_right
        
        return new_left, new_right
    
    def _apply_binaural(
        self,
        left: np.ndarray,
        right: np.ndarray,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Apply binaural enhancement."""
        # Crossfeed for natural headphone listening
        
        crossfeed_delay = int(self.sr * 0.0003)  # ~300 microseconds
        crossfeed_gain = 0.15
        
        new_left = left.copy()
        new_right = right.copy()
        
        if crossfeed_delay < len(left):
            # Delayed crossfeed with high frequency rolloff
            fft_right = np.fft.rfft(right)
            freqs = np.fft.rfftfreq(len(right), 1/self.sr)
            
            rolloff = 1 - 0.5 * np.clip((freqs - 2000) / 2000, 0, 1)
            crossed = np.fft.irfft(fft_right * rolloff * crossfeed_gain, len(right))
            
            new_left[crossfeed_delay:] += crossed[:-crossfeed_delay]
            
            # Same for other channel
            fft_left = np.fft.rfft(left)
            crossed = np.fft.irfft(fft_left * rolloff * crossfeed_gain, len(left))
            new_right[crossfeed_delay:] += crossed[:-crossfeed_delay]
        
        return new_left, new_right
    
    def _calculate_immersion(
        self,
        left: np.ndarray,
        right: np.ndarray,
    ) -> float:
        """Calculate spatial immersion score."""
        # Correlation between channels (lower = wider)
        if len(left) == 0 or len(right) == 0:
            return 0.5
        
        correlation = np.corrcoef(left, right)[0, 1]
        if np.isnan(correlation):
            correlation = 1.0
        
        width_score = 1 - abs(correlation)
        
        # Spectral difference between channels
        fft_left = np.abs(np.fft.rfft(left))
        fft_right = np.abs(np.fft.rfft(right))
        
        spectral_diff = np.mean(np.abs(fft_left - fft_right)) / (np.mean(fft_left + fft_right) + 1e-10)
        
        return (width_score + min(1.0, spectral_diff * 5)) / 2
    
    def position_3d(
        self,
        audio: np.ndarray,
        azimuth: float = 0,  # -180 to 180 degrees
        elevation: float = 0,  # -90 to 90 degrees
        distance: float = 1.0,  # 0 to infinity
    ) -> Tuple[np.ndarray, np.ndarray]:
        """Position audio in 3D space."""
        # Convert to radians
        az_rad = np.radians(azimuth)
        el_rad = np.radians(elevation)
        
        # Calculate ILD (Interaural Level Difference)
        ild = self.ild_max * np.sin(az_rad)
        
        # Calculate ITD (Interaural Time Difference)
        itd = self.itd_max * np.sin(az_rad)
        itd_samples = int(abs(itd) * self.sr)
        
        # Apply to channels
        if azimuth >= 0:
            # Sound on right
            left_gain = 10 ** (-ild / 20)
            right_gain = 1.0
            left_delay = itd_samples
            right_delay = 0
        else:
            # Sound on left
            left_gain = 1.0
            right_gain = 10 ** (ild / 20)
            left_delay = 0
            right_delay = itd_samples
        
        # Distance attenuation
        distance_gain = 1 / (distance + 0.1)
        left_gain *= distance_gain
        right_gain *= distance_gain
        
        # Apply
        left = np.zeros_like(audio)
        right = np.zeros_like(audio)
        
        if left_delay < len(audio):
            left[left_delay:] = audio[:-left_delay] * left_gain if left_delay > 0 else audio * left_gain
        if right_delay < len(audio):
            right[right_delay:] = audio[:-right_delay] * right_gain if right_delay > 0 else audio * right_gain
        
        return left.astype(np.float32), right.astype(np.float32)

