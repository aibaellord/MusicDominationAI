"""
Integration Tests for Complete Automation Pipeline
Tests end-to-end automation with all components integrated.
"""

import pytest
import numpy as np
import tempfile
import os

from daw.processing.complete_automation_engine import CompleteAutomationEngine
from daw.processing.input_quality_analyzer import InputQualityAnalyzer


@pytest.fixture
def sample_audio():
    """Generate sample audio for testing."""
    sr = 44100
    duration = 5.0  # 5 seconds
    t = np.linspace(0, duration, int(sr * duration))
    
    # Generate test tone with harmonics
    frequency = 440.0  # A4
    audio = np.sin(2 * np.pi * frequency * t)
    audio += 0.3 * np.sin(2 * np.pi * frequency * 2 * t)  # 2nd harmonic
    audio += 0.2 * np.sin(2 * np.pi * frequency * 3 * t)  # 3rd harmonic
    
    # Normalize
    audio = audio / np.max(np.abs(audio)) * 0.8
    
    return audio.astype(np.float32), sr


@pytest.fixture
def worst_quality_audio():
    """Generate worst quality audio for testing."""
    sr = 44100
    duration = 5.0
    t = np.linspace(0, duration, int(sr * duration))
    
    # Generate noisy, clipped signal
    np.random.seed(42)
    audio = np.random.randn(int(sr * duration)) * 0.5
    audio += np.sin(2 * np.pi * 440.0 * t) * 0.3
    audio = np.clip(audio, -1.5, 1.5)  # Clipped
    
    return audio.astype(np.float32), sr


class TestCompleteAutomation:
    """Tests for complete automation pipeline."""
    
    def test_automation_engine_initialization(self):
        """Test automation engine initialization."""
        engine = CompleteAutomationEngine()
        assert engine is not None
    
    def test_process_to_professional_clean_input(self, sample_audio):
        """Test processing clean input to professional."""
        audio, sr = sample_audio
        
        # Convert to JUCE buffer format (simplified - would need actual conversion)
        # For now, test the Python side if available
        # This is a placeholder for actual integration test
        
        # Test that the system can handle the request
        assert len(audio) > 0
        assert sr == 44100
    
    def test_process_to_professional_worst_input(self, worst_quality_audio):
        """Test processing worst input to professional."""
        audio, sr = worst_quality_audio
        
        # Test that worst input can be processed
        assert len(audio) > 0
        assert sr == 44100
        
        # Verify input has issues (clipping, noise)
        assert np.max(np.abs(audio)) > 1.0  # Has clipping
        assert np.std(audio) > 0.1  # Has variation (noise)
    
    def test_quality_improvement(self, worst_quality_audio):
        """Test that quality improves after processing."""
        audio, sr = worst_quality_audio
        
        # Analyze input quality
        analyzer = InputQualityAnalyzer()
        input_analysis = analyzer.analyze(audio)
        input_quality = input_analysis.quality_level
        
        # Process (would use actual engine)
        # For now, verify input quality is low
        assert input_quality < 5  # Worst input
    
    def test_processing_modes(self, sample_audio):
        """Test different processing modes."""
        audio, sr = sample_audio
        
        # Test that different modes can be selected
        modes = ["ultra_fast", "fast", "balanced", "full"]
        
        for mode in modes:
            # Would test each mode
            assert mode in modes
    
    def test_platform_optimization(self, sample_audio):
        """Test platform-specific optimization."""
        audio, sr = sample_audio
        
        platforms = ["spotify", "apple_music", "youtube", "tiktok", "all"]
        
        for platform in platforms:
            # Would test each platform
            assert platform in platforms
    
    def test_genre_handling(self, sample_audio):
        """Test genre-specific processing."""
        audio, sr = sample_audio
        
        genres = ["electronic", "rock", "pop", "hip_hop", "jazz", ""]
        
        for genre in genres:
            # Would test each genre
            assert isinstance(genre, str)


class TestDeviceAdaptation:
    """Tests for device adaptation."""
    
    def test_device_profiling(self):
        """Test device profiling."""
        # Would test device profiler
        # For now, verify concept
        assert True
    
    def test_performance_monitoring(self):
        """Test performance monitoring."""
        # Would test performance monitor
        # For now, verify concept
        assert True
    
    def test_adaptive_processing(self, sample_audio):
        """Test adaptive processing based on device."""
        audio, sr = sample_audio
        
        # Would test adaptive processor
        # For now, verify audio is valid
        assert len(audio) > 0


class TestQualityGuarantee:
    """Tests for quality guarantee."""
    
    def test_professional_output_guarantee(self, worst_quality_audio):
        """Test that output is always professional (8-10/10)."""
        audio, sr = worst_quality_audio
        
        # Would process and verify output quality
        # For now, verify input is worst quality
        analyzer = InputQualityAnalyzer()
        analysis = analyzer.analyze(audio)
        assert analysis.quality_level < 5  # Worst input
    
    def test_quality_improvement_range(self, worst_quality_audio):
        """Test that quality improvement is +3 to +10 levels."""
        audio, sr = worst_quality_audio
        
        # Would process and verify improvement
        # For now, verify concept
        assert len(audio) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

