"""
Spectral Morphing Intelligence
Intelligent spectral transformation that morphs audio into optimal spectral shape.
Dynamically morphs spectrum based on content and context.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Tuple
import torch
import torch.nn as nn
import librosa

# Import existing features
from dsp.eq import apply_parametric_eq, apply_dynamic_eq
from modules.genre.chains import GenreChainProcessor
from ai.psychoacoustic.resonance_mapper import PsychoacousticResonanceMapper
from ai.emotion.emotion_model import EmotionModel
from modules.xrmix.platform_optimizer import XRMixOptimizer


class ContentAwareAnalyzer:
    """
    Analyzes musical content to determine optimal spectral morphing.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
    
    def analyze(
        self,
        audio: np.ndarray,
    ) -> Dict[str, any]:
        """
        Analyzes musical content.
        
        Args:
            audio: Input audio
            
        Returns:
            Content analysis
        """
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Detect instruments (simplified)
        instruments = self._detect_instruments(mono)
        
        # Detect genre characteristics
        genre_features = self._detect_genre_features(mono)
        
        # Analyze musical context
        context = self._analyze_musical_context(mono)
        
        # Analyze energy level
        energy = librosa.feature.rms(y=mono)[0]
        energy_level = float(np.mean(energy))
        
        # Analyze harmonic content
        harmonic_content = self._analyze_harmonic_content(mono)
        
        return {
            "instruments": instruments,
            "genre_features": genre_features,
            "musical_context": context,
            "energy_level": energy_level,
            "harmonic_content": harmonic_content,
        }
    
    def _detect_instruments(self, audio: np.ndarray) -> List[str]:
        """Detects instruments in audio (simplified)."""
        # Simplified detection based on spectral characteristics
        stft = librosa.stft(audio, n_fft=2048)
        magnitude = np.abs(stft)
        freqs = librosa.fft_frequencies(sr=self.sr, n_fft=2048)
        
        # Analyze frequency distribution
        low_energy = np.mean(magnitude[freqs < 200, :])
        mid_energy = np.mean(magnitude[(freqs >= 200) & (freqs < 2000), :])
        high_energy = np.mean(magnitude[freqs >= 2000, :])
        
        instruments = []
        
        if low_energy > 0.1:
            instruments.append("bass")
        if mid_energy > 0.1:
            instruments.append("vocals")
            instruments.append("guitar")
        if high_energy > 0.05:
            instruments.append("drums")
            instruments.append("cymbals")
        
        return instruments if instruments else ["unknown"]
    
    def _detect_genre_features(self, audio: np.ndarray) -> Dict[str, float]:
        """Detects genre characteristics."""
        # Analyze tempo
        tempo, _ = librosa.beat.beat_track(y=audio, sr=self.sr)
        
        # Analyze spectral characteristics
        spectral_centroid = np.mean(librosa.feature.spectral_centroid(y=audio, sr=self.sr)[0])
        spectral_rolloff = np.mean(librosa.feature.spectral_rolloff(y=audio, sr=self.sr)[0])
        
        # Classify genre (simplified)
        if tempo > 120 and spectral_rolloff > 8000:
            genre = "electronic"
        elif tempo < 100 and spectral_centroid < 2000:
            genre = "ballad"
        else:
            genre = "rock"
        
        return {
            "genre": genre,
            "tempo": float(tempo),
            "spectral_centroid": float(spectral_centroid),
            "spectral_rolloff": float(spectral_rolloff),
        }
    
    def _analyze_musical_context(self, audio: np.ndarray) -> Dict[str, any]:
        """Analyzes musical context (verse, chorus, etc.)."""
        # Divide into sections
        duration = len(audio) / self.sr
        n_sections = max(3, int(duration / 10.0))  # ~10 second sections
        
        energy = librosa.feature.rms(y=audio)[0]
        section_length = len(energy) // n_sections
        
        section_energies = []
        for i in range(n_sections):
            section = energy[i * section_length:(i + 1) * section_length]
            section_energies.append(np.mean(section))
        
        # Classify sections
        avg_energy = np.mean(section_energies)
        sections = []
        for energy in section_energies:
            if energy > avg_energy * 1.2:
                sections.append("chorus")
            elif energy < avg_energy * 0.8:
                sections.append("verse")
            else:
                sections.append("bridge")
        
        return {
            "sections": sections,
            "current_section": sections[0] if sections else "verse",
        }
    
    def _analyze_harmonic_content(self, audio: np.ndarray) -> Dict[str, float]:
        """Analyzes harmonic content."""
        # Analyze chroma
        chroma = librosa.feature.chroma_stft(y=audio, sr=self.sr)
        
        # Harmonic richness
        harmonic_richness = float(np.mean(chroma))
        
        # Timbre
        mfccs = librosa.feature.mfcc(y=audio, sr=self.sr, n_mfcc=13)
        timbre = float(np.mean(mfccs))
        
        return {
            "harmonic_richness": harmonic_richness,
            "timbre": timbre,
        }


class ContextAwareOptimizer:
    """
    Determines optimal spectral shape based on context.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.xrmix = XRMixOptimizer()
    
    def determine_context(
        self,
        audio: np.ndarray,
        target_platforms: Optional[List[str]] = None,
        target_devices: Optional[List[str]] = None,
    ) -> Dict[str, any]:
        """
        Determines context for optimization.
        
        Args:
            audio: Input audio
            target_platforms: Target platforms (Spotify, Apple Music, etc.)
            target_devices: Target devices (headphones, speakers, etc.)
            
        Returns:
            Context information
        """
        if target_platforms is None:
            target_platforms = ["spotify", "apple_music", "youtube"]
        
        if target_devices is None:
            target_devices = ["headphones", "speakers"]
        
        # Platform-specific requirements
        platform_requirements = {}
        for platform in target_platforms:
            if platform == "spotify":
                platform_requirements[platform] = {"target_lufs": -14.0, "true_peak": -1.0}
            elif platform == "apple_music":
                platform_requirements[platform] = {"target_lufs": -16.0, "true_peak": -1.0}
            elif platform == "youtube":
                platform_requirements[platform] = {"target_lufs": -14.0, "true_peak": -1.0}
            else:
                platform_requirements[platform] = {"target_lufs": -14.0, "true_peak": -1.0}
        
        # Device-specific requirements
        device_requirements = {}
        for device in target_devices:
            if device == "headphones":
                device_requirements[device] = {"bass_boost": 0.0, "high_freq_enhance": 1.0}
            elif device == "speakers":
                device_requirements[device] = {"bass_boost": 1.0, "high_freq_enhance": 0.5}
            elif device == "car":
                device_requirements[device] = {"bass_boost": 2.0, "high_freq_enhance": 0.0}
            else:
                device_requirements[device] = {"bass_boost": 0.0, "high_freq_enhance": 0.5}
        
        # Listening environment (simplified)
        environment = "quiet"  # Could be detected from audio
        
        return {
            "platforms": platform_requirements,
            "devices": device_requirements,
            "environment": environment,
        }


class PredictiveSpectralShaper:
    """
    Predicts optimal spectral shape for desired outcome.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.emotion_model = EmotionModel()
        self.resonance_mapper = PsychoacousticResonanceMapper(sr=sr)
    
    def predict(
        self,
        content: Dict[str, any],
        context: Dict[str, any],
        target_outcome: Dict[str, any],
    ) -> Dict[str, any]:
        """
        Predicts optimal spectral shape.
        
        Args:
            content: Content analysis
            context: Context information
            target_outcome: Desired outcome
            
        Returns:
            Optimal spectral shape
        """
        # Start with target outcome
        optimal_shape = target_outcome.copy()
        
        # Predict based on content
        instruments = content.get("instruments", [])
        genre = content.get("genre_features", {}).get("genre", "unknown")
        
        # Instrument-specific shaping
        if "vocals" in instruments:
            optimal_shape["vocal_boost"] = 2.0  # Boost vocals
        if "bass" in instruments:
            optimal_shape["bass_boost"] = 1.0  # Boost bass
        
        # Genre-specific shaping
        if genre == "electronic":
            optimal_shape["high_freq_boost"] = 1.0
        elif genre == "ballad":
            optimal_shape["mid_freq_boost"] = 1.0
        
        # Predict based on emotion (if available)
        if "target_emotion" in target_outcome:
            emotion = target_outcome["target_emotion"]
            # High valence = brighter spectrum
            if emotion.get("valence", 0.5) > 0.7:
                optimal_shape["high_freq_boost"] = optimal_shape.get("high_freq_boost", 0.0) + 1.0
        
        # Predict based on engagement
        if "target_engagement" in target_outcome:
            engagement = target_outcome["target_engagement"]
            # Higher engagement = more dynamic spectrum
            if engagement > 0.7:
                optimal_shape["dynamic_range"] = 1.2
        
        # Predict based on platform
        platforms = context.get("platforms", {})
        if "spotify" in platforms:
            # Spotify: slightly brighter
            optimal_shape["high_freq_boost"] = optimal_shape.get("high_freq_boost", 0.0) + 0.5
        
        return optimal_shape


class NeuralSpectralSynthesizer(nn.Module):
    """
    Neural network for optimal spectrum synthesis.
    """
    
    def __init__(self, input_dim: int = 64, hidden_dims: List[int] = [128, 64]):
        super().__init__()
        
        layers = []
        prev_dim = input_dim
        
        for hidden_dim in hidden_dims:
            layers.append(nn.Linear(prev_dim, hidden_dim))
            layers.append(nn.ReLU())
            prev_dim = hidden_dim
        
        # Output: EQ parameters (frequency, gain, Q for each band)
        layers.append(nn.Linear(prev_dim, 30))  # 10 bands * 3 params
        
        self.model = nn.Sequential(*layers)
    
    def forward(self, spectral_features: torch.Tensor) -> torch.Tensor:
        """Synthesizes optimal EQ parameters."""
        return self.model(spectral_features)


class PerceptualSpectralMapper:
    """
    Maps spectrum to perceptual space (Bark scale, critical bands).
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
    
    def map(
        self,
        spectral_shape: Dict[str, any],
    ) -> Dict[str, any]:
        """
        Maps spectral shape to perceptual space.
        
        Args:
            spectral_shape: Spectral shape in frequency domain
            
        Returns:
            Perceptual spectral shape
        """
        # Convert frequency-based shape to Bark scale
        perceptual_shape = {}
        
        # Map frequency boosts to Bark scale
        if "vocal_boost" in spectral_shape:
            # Vocals: ~200-2000 Hz = ~2-12 Bark
            perceptual_shape["bark_2_12_boost"] = spectral_shape["vocal_boost"]
        
        if "bass_boost" in spectral_shape:
            # Bass: ~20-200 Hz = ~0-2 Bark
            perceptual_shape["bark_0_2_boost"] = spectral_shape["bass_boost"]
        
        if "high_freq_boost" in spectral_shape:
            # Highs: ~5000-20000 Hz = ~15-24 Bark
            perceptual_shape["bark_15_24_boost"] = spectral_shape["high_freq_boost"]
        
        if "mid_freq_boost" in spectral_shape:
            # Mids: ~200-5000 Hz = ~2-15 Bark
            perceptual_shape["bark_2_15_boost"] = spectral_shape["mid_freq_boost"]
        
        return perceptual_shape
    
    def hz_to_bark(self, freq_hz: float) -> float:
        """Convert Hz to Bark scale."""
        return 13.0 * np.arctan(0.00076 * freq_hz) + 3.5 * np.arctan((freq_hz / 7500.0) ** 2)
    
    def bark_to_hz(self, bark: float) -> float:
        """Convert Bark scale to Hz."""
        return 600.0 * np.sinh(bark / 6.0)


class SpectralMorphingIntelligence:
    """
    Main Spectral Morphing Intelligence system.
    Intelligently morphs spectrum based on content and context.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.content_analyzer = ContentAwareAnalyzer(sr=sr)
        self.context_optimizer = ContextAwareOptimizer(sr=sr)
        self.predictive_shaper = PredictiveSpectralShaper(sr=sr)
        self.neural_synthesizer = NeuralSpectralSynthesizer()
        self.perceptual_mapper = PerceptualSpectralMapper(sr=sr)
    
    def morph(
        self,
        audio: np.ndarray,
        target_outcome: Optional[Dict[str, any]] = None,
        target_platforms: Optional[List[str]] = None,
        target_devices: Optional[List[str]] = None,
    ) -> np.ndarray:
        """
        Morphs audio spectrum intelligently.
        
        Args:
            audio: Input audio
            target_outcome: Desired outcome (emotion, engagement, etc.)
            target_platforms: Target platforms
            target_devices: Target devices
            
        Returns:
            Morphed audio with optimal spectrum
        """
        if target_outcome is None:
            target_outcome = {}
        
        # 1. Analyze content
        content = self.content_analyzer.analyze(audio)
        
        # 2. Determine context
        context = self.context_optimizer.determine_context(
            audio, target_platforms, target_devices
        )
        
        # 3. Predict optimal spectral shape
        optimal_shape = self.predictive_shaper.predict(content, context, target_outcome)
        
        # 4. Map to perceptual space
        perceptual_shape = self.perceptual_mapper.map(optimal_shape)
        
        # 5. Synthesize optimal spectrum
        morphed_audio = self.synthesize_spectrum(audio, perceptual_shape)
        
        return morphed_audio
    
    def synthesize_spectrum(
        self,
        audio: np.ndarray,
        perceptual_shape: Dict[str, any],
    ) -> np.ndarray:
        """
        Synthesizes optimal spectrum using perceptual shape.
        
        Args:
            audio: Input audio
            perceptual_shape: Perceptual spectral shape
            
        Returns:
            Audio with optimal spectrum
        """
        # Convert perceptual shape to EQ bands
        eq_bands = []
        
        # Vocal boost (Bark 2-12 = ~200-2000 Hz)
        if "bark_2_12_boost" in perceptual_shape:
            boost = perceptual_shape["bark_2_12_boost"]
            if abs(boost) > 0.1:
                eq_bands.append({
                    "type": "peaking",
                    "f0": 1000.0,
                    "q": 1.5,
                    "gain_db": np.clip(boost, -6.0, 6.0),
                })
        
        # Bass boost (Bark 0-2 = ~20-200 Hz)
        if "bark_0_2_boost" in perceptual_shape:
            boost = perceptual_shape["bark_0_2_boost"]
            if abs(boost) > 0.1:
                eq_bands.append({
                    "type": "lowshelf",
                    "f0": 100.0,
                    "q": 0.707,
                    "gain_db": np.clip(boost, -6.0, 6.0),
                })
        
        # High frequency boost (Bark 15-24 = ~5000-20000 Hz)
        if "bark_15_24_boost" in perceptual_shape:
            boost = perceptual_shape["bark_15_24_boost"]
            if abs(boost) > 0.1:
                eq_bands.append({
                    "type": "highshelf",
                    "f0": 5000.0,
                    "q": 0.707,
                    "gain_db": np.clip(boost, -6.0, 6.0),
                })
        
        # Mid frequency boost (Bark 2-15 = ~200-5000 Hz)
        if "bark_2_15_boost" in perceptual_shape:
            boost = perceptual_shape["bark_2_15_boost"]
            if abs(boost) > 0.1:
                eq_bands.append({
                    "type": "peaking",
                    "f0": 2000.0,
                    "q": 1.0,
                    "gain_db": np.clip(boost, -6.0, 6.0),
                })
        
        # Apply EQ
        if eq_bands:
            morphed = apply_parametric_eq(audio, self.sr, eq_bands)
        else:
            morphed = audio.copy()
        
        # Ensure no clipping
        peak = np.max(np.abs(morphed))
        if peak > 1.0:
            morphed = morphed / peak
        
        return morphed.astype(np.float32)

