"""
Unit Tests for Sound Quality Components
"""

import pytest
import numpy as np
import soundfile as sf
import tempfile
import os

from dsp.sound_quality.unified_engine import UnifiedSoundQualityEngine
from dsp.perceptual.synthesis_engine import PerceptualAudioSynthesis
from dsp.neural_physics.physics_engine import NeuralAudioPhysics
from dsp.temporal.coherence_mastery import TemporalCoherenceMastery
from dsp.spectral.morphing_intelligence import SpectralMorphingIntelligence
from dsp.dynamics.intelligence import DynamicRangeIntelligence
from dsp.phase.coherence_mastery import PhaseCoherenceMastery
from dsp.harmonic.intelligence import HarmonicIntelligence
from dsp.transient.enhancement import TransientPreservationEnhancement
from dsp.spatial.coherence_mastery import SpatialCoherenceImagingMastery


@pytest.fixture
def sample_audio():
    """Generate sample audio for testing."""
    sr = 44100
    duration = 1.0  # 1 second
    t = np.linspace(0, duration, int(sr * duration))
    
    # Generate test tone with harmonics
    frequency = 440.0  # A4
    audio = np.sin(2 * np.pi * frequency * t)
    audio += 0.3 * np.sin(2 * np.pi * frequency * 2 * t)  # 2nd harmonic
    audio += 0.2 * np.sin(2 * np.pi * frequency * 3 * t)  # 3rd harmonic
    
    # Normalize
    audio = audio / np.max(np.abs(audio)) * 0.8
    
    return audio.astype(np.float32), sr


class TestUnifiedSoundQualityEngine:
    """Tests for Unified Sound Quality Engine."""
    
    def test_initialization(self):
        """Test engine initialization."""
        engine = UnifiedSoundQualityEngine(sr=44100)
        assert engine is not None
        assert engine.sr == 44100
    
    def test_process_basic(self, sample_audio):
        """Test basic processing."""
        audio, sr = sample_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        processed = engine.process(audio)
        
        assert processed is not None
        assert processed.shape == audio.shape
        assert processed.dtype == np.float32
        assert np.max(np.abs(processed)) <= 1.0  # No clipping
    
    def test_process_with_targets(self, sample_audio):
        """Test processing with target perception."""
        audio, sr = sample_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        target_perception = {"target_loudness": -14.0}
        target_outcome = {"target_platforms": ["spotify"]}
        
        processed = engine.process(
            audio,
            target_perception=target_perception,
            target_outcome=target_outcome,
        )
        
        assert processed is not None
        assert np.max(np.abs(processed)) <= 1.0
    
    def test_analyze_quality(self, sample_audio):
        """Test quality analysis."""
        audio, sr = sample_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        analysis = engine.analyze_quality(audio)
        
        assert analysis is not None
        assert "perceptual" in analysis
        assert "physical" in analysis
        assert "temporal_coherence" in analysis
        assert "spectral" in analysis


class TestIndividualComponents:
    """Tests for individual components."""
    
    def test_perceptual_synthesis(self, sample_audio):
        """Test perceptual synthesis component."""
        audio, sr = sample_audio
        component = PerceptualAudioSynthesis(sr=sr)
        
        processed = component.synthesize(audio)
        
        assert processed is not None
        assert processed.shape == audio.shape
        assert np.max(np.abs(processed)) <= 1.0
    
    def test_neural_physics(self, sample_audio):
        """Test neural physics component."""
        audio, sr = sample_audio
        component = NeuralAudioPhysics(sr=sr)
        
        processed = component.process(audio)
        
        assert processed is not None
        assert processed.shape == audio.shape
        assert np.max(np.abs(processed)) <= 1.0
    
    def test_temporal_coherence(self, sample_audio):
        """Test temporal coherence component."""
        audio, sr = sample_audio
        component = TemporalCoherenceMastery(sr=sr)
        
        processed = component.optimize(audio)
        
        assert processed is not None
        assert processed.shape == audio.shape
        assert np.max(np.abs(processed)) <= 1.0
    
    def test_spectral_morphing(self, sample_audio):
        """Test spectral morphing component."""
        audio, sr = sample_audio
        component = SpectralMorphingIntelligence(sr=sr)
        
        processed = component.morph(audio)
        
        assert processed is not None
        assert processed.shape == audio.shape
        assert np.max(np.abs(processed)) <= 1.0
    
    def test_dynamic_intelligence(self, sample_audio):
        """Test dynamic intelligence component."""
        audio, sr = sample_audio
        component = DynamicRangeIntelligence(sr=sr)
        
        processed = component.optimize(audio)
        
        assert processed is not None
        assert processed.shape == audio.shape
        assert np.max(np.abs(processed)) <= 1.0
    
    def test_phase_coherence(self, sample_audio):
        """Test phase coherence component."""
        audio, sr = sample_audio
        component = PhaseCoherenceMastery(sr=sr)
        
        processed = component.optimize(audio)
        
        assert processed is not None
        assert processed.shape == audio.shape
        assert np.max(np.abs(processed)) <= 1.0
    
    def test_harmonic_intelligence(self, sample_audio):
        """Test harmonic intelligence component."""
        audio, sr = sample_audio
        component = HarmonicIntelligence(sr=sr)
        
        processed = component.enhance(audio)
        
        assert processed is not None
        assert processed.shape == audio.shape
        assert np.max(np.abs(processed)) <= 1.0
    
    def test_transient_enhancement(self, sample_audio):
        """Test transient enhancement component."""
        audio, sr = sample_audio
        component = TransientPreservationEnhancement(sr=sr)
        
        processed = component.process(audio)
        
        assert processed is not None
        assert processed.shape == audio.shape
        assert np.max(np.abs(processed)) <= 1.0
    
    def test_spatial_coherence(self, sample_audio):
        """Test spatial coherence component."""
        audio, sr = sample_audio
        # Make stereo
        stereo = np.column_stack([audio, audio])
        component = SpatialCoherenceImagingMastery(sr=sr)
        
        processed = component.optimize(stereo)
        
        assert processed is not None
        assert processed.shape == stereo.shape
        assert np.max(np.abs(processed)) <= 1.0


class TestIntegration:
    """Integration tests."""
    
    def test_all_components_together(self, sample_audio):
        """Test all components working together."""
        audio, sr = sample_audio
        engine = UnifiedSoundQualityEngine(sr=sr)
        
        # Process through all components
        processed = engine.process(audio, processing_mode="full")
        
        assert processed is not None
        assert processed.shape == audio.shape
        assert np.max(np.abs(processed)) <= 1.0
        
        # Verify quality improvement
        # (In real tests, would compare metrics)
        assert True  # Placeholder
    
    def test_processing_pipeline(self, sample_audio):
        """Test complete processing pipeline."""
        audio, sr = sample_audio
        
        # Test each component in sequence
        components = [
            PerceptualAudioSynthesis(sr=sr),
            NeuralAudioPhysics(sr=sr),
            TemporalCoherenceMastery(sr=sr),
            SpectralMorphingIntelligence(sr=sr),
            DynamicRangeIntelligence(sr=sr),
            PhaseCoherenceMastery(sr=sr),
            HarmonicIntelligence(sr=sr),
            TransientPreservationEnhancement(sr=sr),
            SpatialCoherenceImagingMastery(sr=sr),
        ]
        
        processed = audio.copy()
        for component in components:
            if hasattr(component, 'optimize'):
                processed = component.optimize(processed)
            elif hasattr(component, 'process'):
                processed = component.process(processed)
            elif hasattr(component, 'synthesize'):
                processed = component.synthesize(processed)
            elif hasattr(component, 'morph'):
                processed = component.morph(processed)
            elif hasattr(component, 'enhance'):
                processed = component.enhance(processed)
            
            assert np.max(np.abs(processed)) <= 1.0
        
        assert processed is not None
        assert processed.shape == audio.shape


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

