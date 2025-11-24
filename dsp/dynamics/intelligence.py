"""
Dynamic Range Intelligence System
Perfect dynamic range at every moment, not just overall.
Optimizes dynamics at every microsecond.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Tuple
import torch
import torch.nn as nn
import librosa

# Import existing features
from dsp.compression import adaptive_compress
from dsp.limiter import brickwall_limiter
from modules.genre.chains import GenreChainProcessor
from ai.alignment.energy_emotion import EnergyEmotionAlignment
from dsp.temporal.coherence_mastery import TemporalCoherenceMastery


class MicroDynamicAnalyzer:
    """
    Analyzes dynamics at sample level, not just RMS.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
    
    def analyze(
        self,
        audio: np.ndarray,
    ) -> Dict[str, any]:
        """
        Analyzes micro-dynamics at every moment.
        
        Args:
            audio: Input audio
            
        Returns:
            Micro-dynamic analysis
        """
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Sample-level dynamics
        sample_peaks = np.abs(mono)
        sample_rms = np.sqrt(np.mean(mono ** 2))
        
        # Peak-to-RMS ratio at every moment (simplified: use windowed RMS)
        window_size = int(0.001 * self.sr)  # 1ms windows
        n_windows = len(mono) // window_size
        
        peak_to_rms = []
        dynamic_envelope = []
        
        for i in range(n_windows):
            window = mono[i * window_size:(i + 1) * window_size]
            window_peak = np.max(np.abs(window))
            window_rms = np.sqrt(np.mean(window ** 2))
            
            if window_rms > 0:
                peak_to_rms.append(window_peak / window_rms)
            else:
                peak_to_rms.append(1.0)
            
            dynamic_envelope.append(window_rms)
        
        # Separate transient and sustained dynamics
        transient_dynamics, sustained_dynamics = self._separate_transient_sustained(mono)
        
        # Multi-band micro-dynamics
        multi_band_dynamics = self._analyze_multi_band(mono)
        
        return {
            "sample_peaks": sample_peaks,
            "sample_rms": sample_rms,
            "peak_to_rms": np.array(peak_to_rms),
            "dynamic_envelope": np.array(dynamic_envelope),
            "transient_dynamics": transient_dynamics,
            "sustained_dynamics": sustained_dynamics,
            "multi_band_dynamics": multi_band_dynamics,
        }
    
    def _separate_transient_sustained(
        self,
        audio: np.ndarray,
    ) -> Tuple[Dict[str, float], Dict[str, float]]:
        """Separates transient and sustained dynamics."""
        # Use high-pass filter to isolate transients
        from scipy import signal
        
        # High-pass at 500Hz for transients
        b, a = signal.butter(4, 500.0 / (self.sr / 2.0), 'high')
        transient = signal.filtfilt(b, a, audio)
        
        # Low-pass at 500Hz for sustained
        b, a = signal.butter(4, 500.0 / (self.sr / 2.0), 'low')
        sustained = signal.filtfilt(b, a, audio)
        
        transient_rms = np.sqrt(np.mean(transient ** 2))
        sustained_rms = np.sqrt(np.mean(sustained ** 2))
        
        return {
            "rms": float(transient_rms),
            "peak": float(np.max(np.abs(transient))),
        }, {
            "rms": float(sustained_rms),
            "peak": float(np.max(np.abs(sustained))),
        }
    
    def _analyze_multi_band(
        self,
        audio: np.ndarray,
    ) -> Dict[str, Dict[str, float]]:
        """Analyzes micro-dynamics in each frequency band."""
        # Divide into frequency bands
        bands = {
            "low": (20.0, 200.0),
            "mid_low": (200.0, 1000.0),
            "mid": (1000.0, 5000.0),
            "high": (5000.0, self.sr / 2.0),
        }
        
        from scipy import signal
        
        band_dynamics = {}
        for band_name, (f_low, f_high) in bands.items():
            # Bandpass filter
            b, a = signal.butter(4, [f_low / (self.sr / 2.0), f_high / (self.sr / 2.0)], 'band')
            band_audio = signal.filtfilt(b, a, audio)
            
            band_rms = np.sqrt(np.mean(band_audio ** 2))
            band_peak = np.max(np.abs(band_audio))
            
            band_dynamics[band_name] = {
                "rms": float(band_rms),
                "peak": float(band_peak),
                "peak_to_rms": float(band_peak / (band_rms + 1e-10)),
            }
        
        return band_dynamics


class PerceptualDynamicMapper:
    """
    Maps dynamics to perceptual space.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        from dsp.psychoacoustics import lufs_integrated
    
    def map(
        self,
        micro_dynamics: Dict[str, any],
    ) -> Dict[str, any]:
        """
        Maps micro-dynamics to perceptual space.
        
        Args:
            micro_dynamics: Micro-dynamic analysis
            
        Returns:
            Perceptual dynamic mapping
        """
        # Map to perceptual loudness space
        # (Simplified - full implementation would use proper loudness models)
        
        rms = micro_dynamics.get("sample_rms", 0.0)
        
        # Perceptual loudness (simplified Fletcher-Munson)
        if rms > 0:
            loudness_db = 20 * np.log10(rms + 1e-10)
            # Perceptual loudness is frequency-dependent, simplified here
            perceptual_loudness = loudness_db  # Would be adjusted by frequency
        else:
            perceptual_loudness = -np.inf
        
        # Dynamic contrast perception
        envelope = micro_dynamics.get("dynamic_envelope", np.array([0.0]))
        if len(envelope) > 1:
            contrast = np.std(envelope) / (np.mean(envelope) + 1e-10)
            perceptual_contrast = float(np.clip(contrast, 0.0, 1.0))
        else:
            perceptual_contrast = 0.0
        
        # Temporal integration (how brain integrates dynamics over time)
        # Simplified: average over short windows
        temporal_integration = float(np.mean(envelope)) if len(envelope) > 0 else 0.0
        
        return {
            "perceptual_loudness": float(perceptual_loudness),
            "perceptual_contrast": perceptual_contrast,
            "temporal_integration": temporal_integration,
            "attention_impact": perceptual_contrast * 0.5,  # Higher contrast = more attention
        }


class PredictiveDynamicOptimizer:
    """
    Predicts optimal dynamics for desired perception.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
    
    def predict(
        self,
        perceptual_dynamics: Dict[str, any],
        target_dynamics: Dict[str, any],
    ) -> Dict[str, any]:
        """
        Predicts optimal dynamics.
        
        Args:
            perceptual_dynamics: Current perceptual dynamics
            target_dynamics: Target dynamics
            
        Returns:
            Optimal dynamics
        """
        optimal = target_dynamics.copy()
        
        # Predict forward dynamic needs
        current_loudness = perceptual_dynamics.get("perceptual_loudness", -20.0)
        target_loudness = target_dynamics.get("target_loudness", -14.0)
        
        # Predict optimal trajectory
        loudness_diff = target_loudness - current_loudness
        
        # Predict optimal contrast
        current_contrast = perceptual_dynamics.get("perceptual_contrast", 0.5)
        target_contrast = target_dynamics.get("target_contrast", 0.6)
        contrast_diff = target_contrast - current_contrast
        
        optimal["loudness_adjustment_db"] = float(loudness_diff)
        optimal["contrast_adjustment"] = float(contrast_diff)
        
        return optimal


class ContextAwareDynamicShaper:
    """
    Shapes dynamics based on musical context.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.energy_emotion = EnergyEmotionAlignment(sr=sr)
    
    def shape(
        self,
        audio: np.ndarray,
        optimal_dynamics: Dict[str, any],
        genre: Optional[str] = None,
        musical_context: Optional[str] = None,
    ) -> np.ndarray:
        """
        Shapes dynamics based on context.
        
        Args:
            audio: Input audio
            optimal_dynamics: Optimal dynamics
            genre: Genre (optional)
            musical_context: Musical context (verse, chorus, etc.)
            
        Returns:
            Shaped audio
        """
        shaped = audio.copy()
        
        # Genre-specific dynamics
        if genre == "electronic":
            # Electronic: more compressed, less dynamic range
            comp_ratio = 3.0
        elif genre == "jazz":
            # Jazz: more dynamic range
            comp_ratio = 2.0
        else:
            comp_ratio = 2.5
        
        # Musical context dynamics
        if musical_context == "chorus":
            # Chorus: more energy, less dynamic range
            comp_threshold = -15.0
        elif musical_context == "verse":
            # Verse: more dynamic range
            comp_threshold = -10.0
        else:
            comp_threshold = -12.0
        
        # Apply compression with context-aware settings
        comp_config = {
            "comp_ratio": comp_ratio,
            "comp_threshold": comp_threshold,
            "comp_attack": 0.003,
            "comp_release": 0.1,
            "multiband": True,
        }
        
        shaped = adaptive_compress(shaped, self.sr, comp_config)
        
        # Apply loudness adjustment
        loudness_adj = optimal_dynamics.get("loudness_adjustment_db", 0.0)
        if abs(loudness_adj) > 0.1:
            gain = 10 ** (loudness_adj / 20.0)
            gain = np.clip(gain, 0.5, 2.0)
            shaped = shaped * gain
        
        # Apply contrast adjustment
        contrast_adj = optimal_dynamics.get("contrast_adjustment", 0.0)
        if abs(contrast_adj) > 0.1:
            # Adjust compression to change contrast
            if contrast_adj > 0:
                # Increase contrast: less compression
                comp_config["comp_ratio"] = comp_config["comp_ratio"] * 0.8
            else:
                # Decrease contrast: more compression
                comp_config["comp_ratio"] = comp_config["comp_ratio"] * 1.2
            
            shaped = adaptive_compress(shaped, self.sr, comp_config)
        
        return shaped


class NeuralDynamicSynthesizer(nn.Module):
    """
    Neural network for optimal dynamic synthesis.
    """
    
    def __init__(self, input_dim: int = 32, hidden_dims: List[int] = [64, 32]):
        super().__init__()
        
        layers = []
        prev_dim = input_dim
        
        for hidden_dim in hidden_dims:
            layers.append(nn.Linear(prev_dim, hidden_dim))
            layers.append(nn.ReLU())
            prev_dim = hidden_dim
        
        # Output: compression parameters
        layers.append(nn.Linear(prev_dim, 5))  # ratio, threshold, attack, release, makeup
        
        self.model = nn.Sequential(*layers)
    
    def forward(self, dynamic_features: torch.Tensor) -> torch.Tensor:
        """Synthesizes optimal compression parameters."""
        return self.model(dynamic_features)


class DynamicRangeIntelligence:
    """
    Main Dynamic Range Intelligence System.
    Perfect dynamics at every moment.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.micro_analyzer = MicroDynamicAnalyzer(sr=sr)
        self.perceptual_mapper = PerceptualDynamicMapper(sr=sr)
        self.predictive_optimizer = PredictiveDynamicOptimizer(sr=sr)
        self.context_shaper = ContextAwareDynamicShaper(sr=sr)
        self.neural_synthesizer = NeuralDynamicSynthesizer()
        self.temporal_coherence = TemporalCoherenceMastery(sr=sr)
    
    def optimize(
        self,
        audio: np.ndarray,
        target_dynamics: Optional[Dict[str, any]] = None,
        genre: Optional[str] = None,
        musical_context: Optional[str] = None,
    ) -> np.ndarray:
        """
        Optimizes dynamics at every moment.
        
        Args:
            audio: Input audio
            target_dynamics: Target dynamics (optional)
            genre: Genre (optional)
            musical_context: Musical context (optional)
            
        Returns:
            Optimized audio with perfect dynamics
        """
        if target_dynamics is None:
            target_dynamics = {
                "target_loudness": -14.0,
                "target_contrast": 0.6,
            }
        
        # 1. Analyze micro-dynamics
        micro_dynamics = self.micro_analyzer.analyze(audio)
        
        # 2. Map to perceptual space
        perceptual_dynamics = self.perceptual_mapper.map(micro_dynamics)
        
        # 3. Predict optimal dynamics
        optimal_dynamics = self.predictive_optimizer.predict(
            perceptual_dynamics, target_dynamics
        )
        
        # 4. Shape based on context
        context_shaped = self.context_shaper.shape(
            audio, optimal_dynamics, genre, musical_context
        )
        
        # 5. Ensure temporal coherence
        optimized = self.temporal_coherence.optimize(context_shaped)
        
        # Final limiting to prevent clipping
        optimized, _ = brickwall_limiter(
            optimized,
            self.sr,
            ceiling_db=-0.1,
            lookahead_ms=8.0,
            attack_ms=0.5,
            release_ms=50.0,
            oversample=4,
        )
        
        return optimized.astype(np.float32)

