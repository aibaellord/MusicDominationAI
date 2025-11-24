"""
Integration tests for full processing pipeline.
Tests end-to-end workflows from ingestion to mastering.
"""

import pytest
import numpy as np
import soundfile as sf
import tempfile
import os
from pathlib import Path

from ai.feature_extraction import preprocess_and_extract
from ai.recursive_optimizer import optimize
from modules.mastersmith.service import master_audio
from modules.takemaster.service import fuse_audio_from_takes
from modules.agents.orchestrator import AgentOrchestrator


@pytest.fixture
def sample_audio():
    """Generate sample audio for testing"""
    sr = 44100
    duration = 5.0  # 5 seconds
    t = np.linspace(0, duration, int(sr * duration))
    # Generate a simple tone with some harmonics
    audio = (
        0.3 * np.sin(2 * np.pi * 440 * t) +  # A4
        0.2 * np.sin(2 * np.pi * 880 * t) +  # A5
        0.1 * np.sin(2 * np.pi * 1320 * t)   # E6
    )
    # Add some noise
    audio += 0.05 * np.random.randn(len(audio))
    # Normalize
    audio = audio / (np.max(np.abs(audio)) + 1e-8) * 0.8
    return audio.astype(np.float32), sr


@pytest.fixture
def temp_audio_file(sample_audio):
    """Create temporary audio file"""
    audio, sr = sample_audio
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        sf.write(f.name, audio, sr)
        yield f.name
    os.unlink(f.name)


def test_feature_extraction(temp_audio_file):
    """Test feature extraction pipeline"""
    take_id = "test_take_001"
    features = preprocess_and_extract(temp_audio_file, take_id)
    
    assert "rms" in features
    assert "mfcc" in features
    assert "mel_spectrogram" in features
    assert "tempo" in features
    assert "quality_score" in features
    assert "emotion_seed" in features
    assert features["quality_score"] > 0
    assert len(features["emotion_seed"]) == 4


def test_optimization_pipeline(sample_audio):
    """Test optimization pipeline"""
    audio, sr = sample_audio
    
    # Create mock take features
    take_features = {
        "take1": {
            "quality_score": 0.8,
            "emotion_seed": np.array([0.6, 0.7, 0.5, 0.8], dtype=np.float32),
            "rms": np.ones(100, dtype=np.float32) * 0.5,
        }
    }
    
    target_emotion = [0.6, 0.7, 0.5, 0.8]
    
    # Run optimization (with reduced iterations for speed)
    best_config, best_score, trace = optimize(
        take_features,
        target_emotion,
        max_iters=20,  # Reduced for testing
        parallel=2,
    )
    
    assert best_config is not None
    assert best_score > 0
    assert len(trace) > 0
    assert "mix_gain" in best_config


def test_mastering_pipeline(temp_audio_file):
    """Test mastering pipeline"""
    audio, sr = sf.read(temp_audio_file, dtype="float32")
    if audio.ndim > 1:
        audio = np.mean(audio, axis=1)
    
    # Master audio
    mastered, metadata = master_audio(
        audio,
        sr,
        target_lufs=-14.0,
        device_profile="spotify",
    )
    
    assert mastered is not None
    assert len(mastered) > 0
    assert "lufs" in metadata
    assert metadata["lufs"] is not None


def test_multi_take_fusion(sample_audio):
    """Test multi-take fusion"""
    audio, sr = sample_audio
    
    # Create multiple takes (slightly different)
    take_audio = {
        "take1": audio,
        "take2": audio * 0.9 + 0.1 * np.random.randn(len(audio)),
        "take3": audio * 1.1 + 0.05 * np.random.randn(len(audio)),
    }
    
    take_features = {
        "take1": {
            "quality_score": 0.8,
            "emotion_seed": np.array([0.6, 0.7, 0.5, 0.8], dtype=np.float32),
        },
        "take2": {
            "quality_score": 0.7,
            "emotion_seed": np.array([0.5, 0.6, 0.4, 0.7], dtype=np.float32),
        },
        "take3": {
            "quality_score": 0.9,
            "emotion_seed": np.array([0.7, 0.8, 0.6, 0.9], dtype=np.float32),
        },
    }
    
    # Fuse takes
    fused = fuse_audio_from_takes(
        take_audio,
        take_features,
        sr,
        phrase_aware=True,
        beat_snap=True,
    )
    
    assert fused is not None
    assert len(fused) > 0


def test_stem_aware_processing(sample_audio):
    """Test stem-aware processing"""
    audio, sr = sample_audio
    
    orchestrator = AgentOrchestrator()
    
    # Separate and process
    result = orchestrator.separate_and_process(
        audio,
        sr,
        extract_stem_features=True,
    )
    
    assert "stems" in result
    assert "trace" in result
    assert "vocals" in result["stems"]
    assert "drums" in result["stems"]
    assert "bass" in result["stems"]
    assert "other" in result["stems"]


def test_end_to_end_pipeline(temp_audio_file):
    """Test complete end-to-end pipeline"""
    # 1. Feature extraction
    take_id = "e2e_test"
    features = preprocess_and_extract(temp_audio_file, take_id)
    
    # 2. Optimization
    take_features = {take_id: features}
    target_emotion = features.get("emotion_seed", [0.5, 0.5, 0.5, 0.5])
    
    best_config, best_score, trace = optimize(
        take_features,
        target_emotion,
        max_iters=10,  # Reduced for testing
        parallel=2,
    )
    
    # 3. Mastering
    audio, sr = sf.read(temp_audio_file, dtype="float32")
    if audio.ndim > 1:
        audio = np.mean(audio, axis=1)
    
    mastered, metadata = master_audio(
        audio,
        sr,
        target_lufs=-14.0,
        device_profile="spotify",
    )
    
    # Verify output
    assert mastered is not None
    assert len(mastered) > 0
    assert np.max(np.abs(mastered)) <= 1.0  # No clipping
    assert metadata["lufs"] is not None

