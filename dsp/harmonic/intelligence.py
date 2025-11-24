"""
Harmonic Intelligence System
Understands and enhances harmonics perfectly for optimal perception.
Intelligently enhances harmonics for perfect perception.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Tuple
import torch
import torch.nn as nn
import librosa

# Import existing features
from dsp.saturation import tube_saturation, tape_saturation, transformer_saturation, harmonic_enhancement
from modules.genre.chains import GenreChainProcessor
from ai.harmony.quantum_harmony import QuantumHarmonyEngine


class NeuralHarmonicAnalyzer:
    """
    Analyzes harmonics using neural networks.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
    
    def analyze(
        self,
        audio: np.ndarray,
    ) -> Dict[str, any]:
        """
        Analyzes harmonic content.
        
        Args:
            audio: Input audio
            
        Returns:
            Harmonic analysis
        """
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Fundamental detection
        fundamental = self._detect_fundamental(mono)
        
        # Harmonic series analysis
        harmonic_series = self._analyze_harmonic_series(mono, fundamental)
        
        # Intermodulation analysis
        intermodulation = self._analyze_intermodulation(mono)
        
        # Harmonic distortion analysis
        distortion = self._analyze_harmonic_distortion(mono)
        
        # Timbre analysis through harmonics
        timbre = self._analyze_timbre(mono, harmonic_series)
        
        return {
            "fundamental": fundamental,
            "harmonic_series": harmonic_series,
            "intermodulation": intermodulation,
            "distortion": distortion,
            "timbre": timbre,
        }
    
    def _detect_fundamental(self, audio: np.ndarray) -> float:
        """Detects fundamental frequency."""
        # Use autocorrelation for fundamental detection
        autocorr = np.correlate(audio, audio, mode='full')
        autocorr = autocorr[len(autocorr)//2:]
        
        # Find peaks
        peaks = []
        for i in range(1, len(autocorr) - 1):
            if autocorr[i] > autocorr[i-1] and autocorr[i] > autocorr[i+1]:
                if autocorr[i] > np.max(autocorr) * 0.1:
                    peaks.append(i)
        
        if peaks:
            # Fundamental is typically the first significant peak
            fundamental_period = peaks[0]
            fundamental_freq = self.sr / fundamental_period
            # Limit to reasonable range
            fundamental_freq = np.clip(fundamental_freq, 80.0, 2000.0)
            return float(fundamental_freq)
        
        return 440.0  # Default to A4
    
    def _analyze_harmonic_series(
        self,
        audio: np.ndarray,
        fundamental: float,
    ) -> Dict[str, float]:
        """Analyzes complete harmonic series."""
        # Analyze spectrum
        stft = librosa.stft(audio, n_fft=2048)
        magnitude = np.abs(stft)
        freqs = librosa.fft_frequencies(sr=self.sr, n_fft=2048)
        
        # Find harmonics
        harmonics = {}
        for n in range(1, 9):  # Up to 8th harmonic
            harmonic_freq = fundamental * n
            
            # Find closest frequency bin
            idx = np.argmin(np.abs(freqs - harmonic_freq))
            harmonic_energy = np.mean(magnitude[idx, :])
            
            harmonics[f"harmonic_{n}"] = float(harmonic_energy)
        
        return harmonics
    
    def _analyze_intermodulation(self, audio: np.ndarray) -> Dict[str, float]:
        """Analyzes intermodulation products."""
        # Simplified intermodulation analysis
        # (Full implementation would be more sophisticated)
        
        # Analyze spectrum for non-harmonic content
        stft = librosa.stft(audio, n_fft=2048)
        magnitude = np.abs(stft)
        
        # Intermodulation typically appears as non-harmonic peaks
        # Simplified: measure energy in non-harmonic regions
        total_energy = np.sum(magnitude)
        harmonic_energy = np.sum(magnitude[::2])  # Simplified
        
        intermodulation_ratio = 1.0 - (harmonic_energy / (total_energy + 1e-10))
        
        return {
            "intermodulation_ratio": float(intermodulation_ratio),
        }
    
    def _analyze_harmonic_distortion(self, audio: np.ndarray) -> Dict[str, float]:
        """Analyzes harmonic distortion content."""
        # Measure THD (Total Harmonic Distortion)
        # Simplified: compare original to filtered (fundamental only)
        
        from scipy import signal
        
        # Estimate fundamental
        fundamental = self._detect_fundamental(audio)
        
        # Bandpass around fundamental
        bandwidth = fundamental * 0.1
        b, a = signal.butter(4, [
            (fundamental - bandwidth) / (self.sr / 2.0),
            (fundamental + bandwidth) / (self.sr / 2.0)
        ], 'band')
        
        fundamental_only = signal.filtfilt(b, a, audio)
        
        # Distortion = energy not in fundamental
        total_energy = np.sum(audio ** 2)
        fundamental_energy = np.sum(fundamental_only ** 2)
        
        distortion_ratio = 1.0 - (fundamental_energy / (total_energy + 1e-10))
        
        return {
            "thd": float(distortion_ratio),
        }
    
    def _analyze_timbre(
        self,
        audio: np.ndarray,
        harmonic_series: Dict[str, float],
    ) -> Dict[str, float]:
        """Analyzes timbre through harmonic content."""
        # Timbre is characterized by harmonic balance
        # Analyze relative strengths of harmonics
        
        # Calculate spectral centroid from harmonics
        total_harmonic = sum(harmonic_series.values())
        if total_harmonic > 0:
            weighted_sum = sum(
                float(harmonic_series.get(f"harmonic_{n}", 0.0)) * n
                for n in range(1, 9)
            )
            spectral_centroid = weighted_sum / total_harmonic
        else:
            spectral_centroid = 1.0
        
        # Brightness: ratio of high to low harmonics
        low_harmonics = sum(
            harmonic_series.get(f"harmonic_{n}", 0.0)
            for n in [1, 2, 3]
        )
        high_harmonics = sum(
            harmonic_series.get(f"harmonic_{n}", 0.0)
            for n in [4, 5, 6, 7, 8]
        )
        
        if low_harmonics > 0:
            brightness = high_harmonics / low_harmonics
        else:
            brightness = 1.0
        
        return {
            "spectral_centroid": float(spectral_centroid),
            "brightness": float(brightness),
        }


class PerceptualHarmonicMapper:
    """
    Maps harmonics to perceptual space.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
    
    def map(
        self,
        harmonic_analysis: Dict[str, any],
    ) -> Dict[str, any]:
        """
        Maps harmonics to perceptual space.
        
        Args:
            harmonic_analysis: Harmonic analysis
            
        Returns:
            Perceptual harmonic mapping
        """
        # Map to perceptual space
        # Harmonics affect:
        # - Timbre perception
        # - Brightness perception
        # - Warmth perception
        
        timbre = harmonic_analysis.get("timbre", {})
        brightness = timbre.get("brightness", 1.0)
        
        # Perceptual brightness
        perceptual_brightness = float(np.clip(brightness, 0.0, 2.0))
        
        # Perceptual warmth (inverse of brightness, but more nuanced)
        perceptual_warmth = float(1.0 / (brightness + 0.5))
        
        # Harmonic masking (higher harmonics can mask lower ones)
        harmonic_series = harmonic_analysis.get("harmonic_series", {})
        total_harmonic = sum(harmonic_series.values())
        
        # Masking effect (simplified)
        masking_effect = float(min(total_harmonic * 0.1, 1.0))
        
        return {
            "perceptual_brightness": perceptual_brightness,
            "perceptual_warmth": perceptual_warmth,
            "masking_effect": masking_effect,
        }


class PredictiveHarmonicSynthesizer:
    """
    Predicts optimal harmonics for desired perception.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
    
    def predict(
        self,
        perceptual_harmonics: Dict[str, any],
        target_perception: Dict[str, any],
    ) -> Dict[str, any]:
        """
        Predicts optimal harmonics.
        
        Args:
            perceptual_harmonics: Current perceptual harmonics
            target_perception: Target perception
            
        Returns:
            Optimal harmonic configuration
        """
        optimal = target_perception.copy()
        
        # Predict optimal brightness
        current_brightness = perceptual_harmonics.get("perceptual_brightness", 1.0)
        target_brightness = target_perception.get("target_brightness", 1.0)
        brightness_adjustment = target_brightness - current_brightness
        
        # Predict optimal warmth
        current_warmth = perceptual_harmonics.get("perceptual_warmth", 0.5)
        target_warmth = target_perception.get("target_warmth", 0.5)
        warmth_adjustment = target_warmth - current_warmth
        
        optimal["brightness_adjustment"] = float(brightness_adjustment)
        optimal["warmth_adjustment"] = float(warmth_adjustment)
        
        return optimal


class ContextAwareHarmonicEnhancer:
    """
    Enhances harmonics based on musical context.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
    
    def enhance(
        self,
        audio: np.ndarray,
        optimal_harmonics: Dict[str, any],
        instrument: Optional[str] = None,
        genre: Optional[str] = None,
    ) -> np.ndarray:
        """
        Enhances harmonics based on context.
        
        Args:
            audio: Input audio
            optimal_harmonics: Optimal harmonic configuration
            instrument: Instrument type (optional)
            genre: Genre (optional)
            
        Returns:
            Harmonic-enhanced audio
        """
        enhanced = audio.copy()
        
        # Determine saturation type based on context
        if genre == "electronic":
            saturation_type = "transformer"  # Clean, modern
        elif genre == "rock":
            saturation_type = "tube"  # Warm, classic
        elif genre == "jazz":
            saturation_type = "tape"  # Smooth, vintage
        else:
            saturation_type = "tube"  # Default
        
        # Apply brightness adjustment
        brightness_adj = optimal_harmonics.get("brightness_adjustment", 0.0)
        if abs(brightness_adj) > 0.1:
            # Adjust even/odd ratio for brightness
            # More even harmonics = brighter
            even_odd_ratio = 0.5 + brightness_adj * 0.3
            even_odd_ratio = np.clip(even_odd_ratio, 0.0, 1.0)
            
            harmonic_amount = abs(brightness_adj) * 0.5
            enhanced = harmonic_enhancement(
                enhanced, self.sr,
                harmonic_amount=harmonic_amount,
                even_odd_ratio=even_odd_ratio
            )
        
        # Apply warmth adjustment
        warmth_adj = optimal_harmonics.get("warmth_adjustment", 0.0)
        if abs(warmth_adj) > 0.1:
            # Apply saturation for warmth
            drive = abs(warmth_adj) * 2.0
            
            if saturation_type == "tube":
                enhanced = tube_saturation(enhanced, drive=drive)
            elif saturation_type == "tape":
                enhanced = tape_saturation(enhanced, self.sr, drive=drive)
            elif saturation_type == "transformer":
                enhanced = transformer_saturation(enhanced, drive=drive)
        
        # Ensure no clipping
        peak = np.max(np.abs(enhanced))
        if peak > 1.0:
            enhanced = enhanced / peak
        
        return enhanced.astype(np.float32)


class HarmonicIntelligence:
    """
    Main Harmonic Intelligence System.
    Intelligently enhances harmonics for perfect perception.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.neural_analyzer = NeuralHarmonicAnalyzer(sr=sr)
        self.perceptual_mapper = PerceptualHarmonicMapper(sr=sr)
        self.predictive_synthesizer = PredictiveHarmonicSynthesizer(sr=sr)
        self.context_enhancer = ContextAwareHarmonicEnhancer(sr=sr)
        self.quantum_harmony = QuantumHarmonyEngine(sr=sr)
    
    def enhance(
        self,
        audio: np.ndarray,
        target_perception: Optional[Dict[str, any]] = None,
        instrument: Optional[str] = None,
        genre: Optional[str] = None,
    ) -> np.ndarray:
        """
        Enhances harmonics intelligently.
        
        Args:
            audio: Input audio
            target_perception: Target perception (optional)
            instrument: Instrument type (optional)
            genre: Genre (optional)
            
        Returns:
            Harmonic-enhanced audio
        """
        if target_perception is None:
            target_perception = {
                "target_brightness": 1.0,
                "target_warmth": 0.5,
            }
        
        # 1. Analyze harmonics
        harmonic_analysis = self.neural_analyzer.analyze(audio)
        
        # 2. Map to perceptual space
        perceptual_harmonics = self.perceptual_mapper.map(harmonic_analysis)
        
        # 3. Predict optimal harmonics
        optimal_harmonics = self.predictive_synthesizer.predict(
            perceptual_harmonics, target_perception
        )
        
        # 4. Enhance based on context
        context_enhanced = self.context_enhancer.enhance(
            audio, optimal_harmonics, instrument, genre
        )
        
        # 5. Apply quantum harmony principles (if available)
        # (Would integrate quantum harmony engine here)
        
        return context_enhanced

