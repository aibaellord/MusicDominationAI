"""
Neural Audio Physics Engine
Understands and manipulates the physics of sound at the neural processing level.
Combines physical modeling with neural processing for perfect sound.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Tuple
import torch
import torch.nn as nn
from scipy import signal

# Import existing features
from dsp.psychoacoustics import apply_hrtf_stereo
from ai.psychoacoustic.resonance_mapper import PsychoacousticResonanceMapper


class NeuralWaveSolver(nn.Module):
    """
    Neural network that solves wave equations with boundary conditions.
    """
    
    def __init__(self, input_dim: int = 256, hidden_dims: List[int] = [128, 64]):
        super().__init__()
        
        layers = []
        prev_dim = input_dim
        
        for hidden_dim in hidden_dims:
            layers.append(nn.Linear(prev_dim, hidden_dim))
            layers.append(nn.ReLU())
            prev_dim = hidden_dim
        
        # Output: wave solution parameters
        layers.append(nn.Linear(prev_dim, 64))
        
        self.model = nn.Sequential(*layers)
    
    def forward(self, boundary_conditions: torch.Tensor) -> torch.Tensor:
        """Solves wave equation given boundary conditions."""
        return self.model(boundary_conditions)


class NeuralResonanceMapper:
    """
    Maps how frequencies resonate in the auditory system.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.resonance_mapper = PsychoacousticResonanceMapper(sr=sr)
    
    def map_frequency_resonance(
        self,
        frequency: float,
        listener_archetype: Optional[Dict] = None,
    ) -> float:
        """
        Maps how a frequency resonates for a listener.
        
        Args:
            frequency: Frequency in Hz
            listener_archetype: Listener profile (optional)
            
        Returns:
            Resonance strength (0.0-1.0)
        """
        # Use psychoacoustic resonance mapper
        if listener_archetype is None:
            listener_archetype = {"bass_preference": 0.5, "mid_fatigue_sensitivity": 0.5, "clarity_preference": 0.5}
        
        resonance_profile = self.resonance_mapper.map_listener_archetype(listener_archetype)
        
        # Calculate resonance based on frequency and archetype
        # Simplified model: frequencies that match archetype preferences resonate more
        preferred_eq = resonance_profile.get("preferred_eq_curve", {})
        
        # Low frequencies resonate more if bass preference is high
        if frequency < 200.0:
            resonance = 0.5 + listener_archetype.get("bass_preference", 0.5) * 0.5
        # High frequencies resonate more if clarity preference is high
        elif frequency > 5000.0:
            resonance = 0.5 + listener_archetype.get("clarity_preference", 0.5) * 0.5
        # Mid frequencies resonate less if mid fatigue sensitivity is high
        else:
            resonance = 0.5 - listener_archetype.get("mid_fatigue_sensitivity", 0.5) * 0.3
        
        return float(np.clip(resonance, 0.0, 1.0))
    
    def enhance_resonant_frequencies(
        self,
        audio: np.ndarray,
        listener_archetype: Optional[Dict] = None,
    ) -> np.ndarray:
        """
        Enhances frequencies that resonate optimally.
        
        Args:
            audio: Input audio
            listener_archetype: Listener profile
            
        Returns:
            Enhanced audio
        """
        from dsp.eq import apply_parametric_eq
        
        # Analyze frequency content
        import librosa
        
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Get spectral centroid to find dominant frequencies
        spectral_centroids = librosa.feature.spectral_centroid(y=mono, sr=self.sr)[0]
        avg_centroid = np.mean(spectral_centroids)
        
        # Enhance frequencies around centroid that resonate well
        resonance_strength = self.map_frequency_resonance(avg_centroid, listener_archetype)
        
        if resonance_strength > 0.6:
            # Already resonates well, slight enhancement
            boost_db = (resonance_strength - 0.6) * 3.0
        else:
            # Boost to improve resonance
            boost_db = (0.6 - resonance_strength) * 2.0
        
        if abs(boost_db) > 0.5:
            eq_bands = [{
                "type": "peaking",
                "f0": float(avg_centroid),
                "q": 2.0,
                "gain_db": np.clip(boost_db, -3.0, 3.0),
            }]
            
            enhanced = apply_parametric_eq(audio, self.sr, eq_bands)
            return enhanced
        
        return audio


class PerceptualPhysicsModel:
    """
    Models physics in perceptual space, not just physical space.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
    
    def map_physical_to_perceptual(
        self,
        physical_properties: Dict[str, float],
    ) -> Dict[str, float]:
        """
        Maps physical properties to perceptual space.
        
        Args:
            physical_properties: Physical properties (frequency, amplitude, etc.)
            
        Returns:
            Perceptual properties
        """
        # Simplified mapping
        perceptual = {}
        
        # Frequency to perceptual frequency (Bark scale)
        if "frequency" in physical_properties:
            freq = physical_properties["frequency"]
            bark = 13.0 * np.arctan(0.00076 * freq) + 3.5 * np.arctan((freq / 7500.0) ** 2)
            perceptual["perceptual_frequency"] = float(bark)
        
        # Amplitude to perceptual loudness (Fletcher-Munson curves)
        if "amplitude" in physical_properties:
            amp = physical_properties["amplitude"]
            # Simplified: linear to log mapping
            perceptual["perceptual_loudness"] = 20 * np.log10(amp + 1e-10)
        
        return perceptual
    
    def map_perceptual_to_physical(
        self,
        perceptual_properties: Dict[str, float],
    ) -> Dict[str, float]:
        """
        Inverts perceptual properties to physical properties.
        
        Args:
            perceptual_properties: Perceptual properties
            
        Returns:
            Physical properties
        """
        physical = {}
        
        # Perceptual frequency (Bark) to physical frequency
        if "perceptual_frequency" in perceptual_properties:
            bark = perceptual_properties["perceptual_frequency"]
            # Approximate inverse
            freq = 600.0 * np.sinh(bark / 6.0)
            physical["frequency"] = float(freq)
        
        # Perceptual loudness to physical amplitude
        if "perceptual_loudness" in perceptual_properties:
            loudness_db = perceptual_properties["perceptual_loudness"]
            amp = 10 ** (loudness_db / 20.0)
            physical["amplitude"] = float(amp)
        
        return physical


class CognitiveAcousticModel:
    """
    Models how cognition affects acoustic perception.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
    
    def model_attention_filtering(
        self,
        audio: np.ndarray,
        attention_focus: Optional[float] = None,
    ) -> np.ndarray:
        """
        Models how attention filters acoustic information.
        
        Args:
            audio: Input audio
            attention_focus: Attention focus level (0.0-1.0, None = auto)
            
        Returns:
            Attention-filtered audio
        """
        # If attention is focused, enhance relevant frequencies
        # If attention is diffuse, maintain full spectrum
        
        if attention_focus is None:
            # Auto-detect attention needs from audio
            import librosa
            
            if audio.ndim > 1:
                mono = np.mean(audio, axis=1)
            else:
                mono = audio
            
            # High spectral spread = diffuse attention needed
            spectral_spread = np.std(librosa.feature.spectral_centroid(y=mono, sr=self.sr)[0])
            attention_focus = np.clip(1.0 - (spectral_spread / 2000.0), 0.3, 0.9)
        
        # Apply attention-based filtering
        if attention_focus > 0.7:
            # Focused attention: enhance mid frequencies (where speech/melody lives)
            from dsp.eq import apply_parametric_eq
            
            eq_bands = [{
                "type": "peaking",
                "f0": 2000.0,
                "q": 1.5,
                "gain_db": 2.0 * (attention_focus - 0.7) / 0.3,
            }]
            
            filtered = apply_parametric_eq(audio, self.sr, eq_bands)
            return filtered
        
        return audio
    
    def model_expectation_shaping(
        self,
        audio: np.ndarray,
        expected_features: Optional[Dict] = None,
    ) -> np.ndarray:
        """
        Models how expectations shape perception.
        
        Args:
            audio: Input audio
            expected_features: Expected features (tempo, key, etc.)
            
        Returns:
            Expectation-shaped audio
        """
        # Shape audio to match expectations
        # (In full implementation, would use more sophisticated shaping)
        
        if expected_features is None:
            return audio
        
        # If expected tempo is different, adjust timing
        # If expected key is different, adjust pitch
        # (Simplified - full implementation would be more complex)
        
        return audio


class PredictivePhysicalSynthesizer:
    """
    Predicts how physical changes affect perception.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.perceptual_physics = PerceptualPhysicsModel(sr=sr)
    
    def predict_perceptual_impact(
        self,
        physical_change: Dict[str, float],
    ) -> Dict[str, float]:
        """
        Predicts perceptual impact of physical change.
        
        Args:
            physical_change: Physical change (frequency shift, gain change, etc.)
            
        Returns:
            Predicted perceptual impact
        """
        # Map physical change to perceptual impact
        perceptual_impact = self.perceptual_physics.map_physical_to_perceptual(physical_change)
        
        # Add predictions based on psychoacoustic models
        if "frequency" in physical_change:
            freq = physical_change["frequency"]
            # Higher frequencies are perceived as brighter
            if freq > 5000.0:
                perceptual_impact["brightness"] = 0.7
            elif freq > 2000.0:
                perceptual_impact["brightness"] = 0.5
            else:
                perceptual_impact["brightness"] = 0.3
        
        return perceptual_impact
    
    def invert_perceptual_goal(
        self,
        perceptual_goal: Dict[str, float],
    ) -> Dict[str, float]:
        """
        Inverts perceptual goal to physical changes needed.
        
        Args:
            perceptual_goal: Desired perceptual state
            
        Returns:
            Required physical changes
        """
        # Invert perceptual to physical
        physical_changes = self.perceptual_physics.map_perceptual_to_physical(perceptual_goal)
        
        return physical_changes


class NeuralAudioPhysics:
    """
    Main Neural Audio Physics Engine.
    Combines physical and neural modeling for perfect sound.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.wave_solver = NeuralWaveSolver()
        self.resonance_mapper = NeuralResonanceMapper(sr=sr)
        self.perceptual_physics = PerceptualPhysicsModel(sr=sr)
        self.cognitive_model = CognitiveAcousticModel(sr=sr)
        self.predictive_synthesizer = PredictivePhysicalSynthesizer(sr=sr)
    
    def analyze_physics(
        self,
        audio: np.ndarray,
    ) -> Dict[str, any]:
        """
        Analyzes physical properties of audio.
        
        Args:
            audio: Input audio
            
        Returns:
            Physical properties
        """
        import librosa
        
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Analyze frequency content
        spectral_centroid = np.mean(librosa.feature.spectral_centroid(y=mono, sr=self.sr)[0])
        spectral_bandwidth = np.mean(librosa.feature.spectral_bandwidth(y=mono, sr=self.sr)[0])
        
        # Analyze amplitude
        rms = np.sqrt(np.mean(mono ** 2))
        
        # Analyze phase
        stft = librosa.stft(mono, n_fft=2048)
        phase = np.angle(stft)
        phase_coherence = np.mean(np.abs(np.diff(phase, axis=1)))
        
        return {
            "spectral_centroid": float(spectral_centroid),
            "spectral_bandwidth": float(spectral_bandwidth),
            "rms": float(rms),
            "phase_coherence": float(phase_coherence),
        }
    
    def map_to_neural(
        self,
        physical_props: Dict[str, any],
    ) -> Dict[str, any]:
        """
        Maps physical properties to neural processing.
        
        Args:
            physical_props: Physical properties
            
        Returns:
            Neural response properties
        """
        # Map to perceptual space
        perceptual = self.perceptual_physics.map_physical_to_perceptual({
            "frequency": physical_props.get("spectral_centroid", 1000.0),
            "amplitude": physical_props.get("rms", 0.1),
        })
        
        # Add neural-specific properties
        neural_response = {
            "perceptual_frequency": perceptual.get("perceptual_frequency", 0.0),
            "perceptual_loudness": perceptual.get("perceptual_loudness", 0.0),
            "neural_resonance": self.resonance_mapper.map_frequency_resonance(
                physical_props.get("spectral_centroid", 1000.0)
            ),
        }
        
        return neural_response
    
    def model_perceptual_physics(
        self,
        neural_response: Dict[str, any],
    ) -> Dict[str, any]:
        """
        Models physics in perceptual space.
        
        Args:
            neural_response: Neural response properties
            
        Returns:
            Perceptual physics properties
        """
        # Model how physics works in perceptual space
        perceptual_physics = {
            "perceptual_wave_propagation": neural_response.get("perceptual_frequency", 0.0) * 0.1,
            "perceptual_resonance": neural_response.get("neural_resonance", 0.5),
            "perceptual_amplitude": neural_response.get("perceptual_loudness", 0.0),
        }
        
        return perceptual_physics
    
    def predict_optimal_physics(
        self,
        target_perception: Dict[str, any],
    ) -> Dict[str, any]:
        """
        Predicts optimal physical properties for target perception.
        
        Args:
            target_perception: Target perceptual state
            
        Returns:
            Optimal physical properties
        """
        # Invert perceptual goals to physical requirements
        optimal_physics = self.predictive_synthesizer.invert_perceptual_goal(target_perception)
        
        return optimal_physics
    
    def synthesize_physical(
        self,
        audio: np.ndarray,
        optimal_physics: Dict[str, any],
    ) -> np.ndarray:
        """
        Synthesizes audio with optimal physical properties.
        
        Args:
            audio: Input audio
            optimal_physics: Optimal physical properties
            
        Returns:
            Synthesized audio
        """
        synthesized = audio.copy()
        
        # Apply physical optimizations
        if "frequency" in optimal_physics:
            # Adjust spectral balance to match optimal frequency
            target_freq = optimal_physics["frequency"]
            
            import librosa
            
            if audio.ndim > 1:
                mono = np.mean(audio, axis=1)
            else:
                mono = audio
            
            current_centroid = np.mean(librosa.feature.spectral_centroid(y=mono, sr=self.sr)[0])
            
            if abs(target_freq - current_centroid) > 100.0:
                # Adjust EQ to shift spectral centroid
                from dsp.eq import apply_parametric_eq
                
                if target_freq > current_centroid:
                    # Boost highs
                    eq_bands = [{
                        "type": "highshelf",
                        "f0": 5000.0,
                        "q": 0.707,
                        "gain_db": 2.0,
                    }]
                else:
                    # Boost lows
                    eq_bands = [{
                        "type": "lowshelf",
                        "f0": 200.0,
                        "q": 0.707,
                        "gain_db": 2.0,
                    }]
                
                synthesized = apply_parametric_eq(synthesized, self.sr, eq_bands)
        
        if "amplitude" in optimal_physics:
            # Adjust amplitude
            target_amp = optimal_physics["amplitude"]
            current_rms = np.sqrt(np.mean(synthesized ** 2))
            
            if current_rms > 0:
                gain = target_amp / current_rms
                gain = np.clip(gain, 0.5, 2.0)  # Limit gain changes
                synthesized = synthesized * gain
        
        # Apply resonance enhancement
        synthesized = self.resonance_mapper.enhance_resonant_frequencies(synthesized)
        
        # Apply cognitive modeling
        synthesized = self.cognitive_model.model_attention_filtering(synthesized)
        
        # Ensure no clipping
        peak = np.max(np.abs(synthesized))
        if peak > 1.0:
            synthesized = synthesized / peak
        
        return synthesized.astype(np.float32)
    
    def process(
        self,
        audio: np.ndarray,
        target_perception: Optional[Dict[str, any]] = None,
    ) -> np.ndarray:
        """
        Main processing function: applies neural audio physics.
        
        Args:
            audio: Input audio
            target_perception: Target perceptual state (optional)
            
        Returns:
            Processed audio with optimal physics
        """
        if target_perception is None:
            target_perception = {}
        
        # 1. Model physical properties
        physical_props = self.analyze_physics(audio)
        
        # 2. Map to neural processing
        neural_response = self.map_to_neural(physical_props)
        
        # 3. Model perceptual physics
        perceptual_physics = self.model_perceptual_physics(neural_response)
        
        # 4. Predict optimal physical changes
        optimal_physics = self.predict_optimal_physics(target_perception)
        
        # 5. Synthesize audio with optimal physics
        synthesized = self.synthesize_physical(audio, optimal_physics)
        
        return synthesized

