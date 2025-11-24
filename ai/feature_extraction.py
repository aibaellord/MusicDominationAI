"""
Feature extraction for audio analysis.
Enhanced with stem-aware feature extraction.
"""

from __future__ import annotations

from typing import Dict, Any, Optional
import os

import numpy as np
import librosa
import soundfile as sf

from ai.utils import get_cache_dir, save_features_hdf5


def compute_basic_features(y: np.ndarray, sr: int) -> Dict[str, Any]:
    """
    Compute basic audio features: RMS, spectral centroid, zero-crossing rate.
    """
    rms = librosa.feature.rms(y=y, frame_length=2048, hop_length=512)[0]
    spectral_centroid = librosa.feature.spectral_centroid(y=y, sr=sr, hop_length=512)[0]
    zcr = librosa.feature.zero_crossing_rate(y, frame_length=2048, hop_length=512)[0]
    
    return {
        "rms": rms.astype(np.float32),
        "spectral_centroid": spectral_centroid.astype(np.float32),
        "zcr": zcr.astype(np.float32),
    }


def compute_advanced_features(y: np.ndarray, sr: int) -> Dict[str, Any]:
    """
    Compute advanced features: MFCC, mel spectrogram, chroma, tempo, pitch.
    """
    # MFCC
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13, hop_length=512)
    
    # Mel spectrogram
    mel_spec = librosa.feature.melspectrogram(y=y, sr=sr, hop_length=512, n_mels=128)
    mel_spec_db = librosa.power_to_db(mel_spec, ref=np.max)
    
    # Chroma
    chroma = librosa.feature.chroma(y=y, sr=sr, hop_length=512)
    
    # Tempo
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr, hop_length=512)
    
    # Pitch (using pyin)
    try:
        f0, voiced_flag, voiced_probs = librosa.pyin(
            y, fmin=librosa.note_to_hz("C2"), fmax=librosa.note_to_hz("C7")
        )
        pitch_mean = float(np.nanmean(f0)) if np.any(~np.isnan(f0)) else 0.0
    except Exception:
        pitch_mean = 0.0
    
    return {
        "mfcc": mfcc.astype(np.float32),
        "mel_spectrogram": mel_spec_db.astype(np.float32),
        "chroma": chroma.astype(np.float32),
        "tempo": float(tempo),
        "pitch_mean": pitch_mean,
    }


def extract_stem_features(
    stems: Dict[str, np.ndarray],
    sr: int,
    take_id: str,
    cache_dir: Optional[str] = None,
) -> Dict[str, Dict[str, Any]]:
    """
    Extract features for each stem separately.
    
    Args:
        stems: Dict mapping stem names to audio arrays
        sr: Sample rate
        take_id: Take identifier for caching
        cache_dir: Optional cache directory
        
    Returns:
        Dict mapping stem names to feature dictionaries
    """
    features_by_stem = {}
    
    for stem_name, stem_audio in stems.items():
        # Convert to mono if needed
        if stem_audio.ndim > 1:
            y = np.mean(stem_audio, axis=1)
        else:
            y = stem_audio
        
        # Compute features
        basic = compute_basic_features(y, sr)
        advanced = compute_advanced_features(y, sr)
        
        # Combine
        features_by_stem[stem_name] = {
            **basic,
            **advanced,
        }
        
        # Cache per stem (optional)
        if cache_dir:
            stem_cache_path = os.path.join(cache_dir, f"{take_id}_{stem_name}_features.h5")
            save_features_hdf5(stem_cache_path, features_by_stem[stem_name])
    
    return features_by_stem


def preprocess_and_extract(path: str, take_id: str) -> Dict[str, Any]:
    """
    Load audio, extract features, and return feature dictionary.
    Enhanced to optionally extract stem-aware features if separation is enabled.
    """
    # Load audio
    y, sr = librosa.load(path, sr=None, mono=False)
    
    # Convert to mono for basic analysis
    if y.ndim > 1:
        y_mono = np.mean(y, axis=1)
    else:
        y_mono = y
    
    # Basic features
    basic = compute_basic_features(y_mono, sr)
    
    # Advanced features
    advanced = compute_advanced_features(y_mono, sr)
    
    # Quality score (placeholder - would use TakeClassifier model)
    quality_score = 0.7  # Placeholder
    
    # Emotion seed (placeholder - would use EmotionModel)
    emotion_seed = np.array([0.5, 0.5, 0.5, 0.5], dtype=np.float32)  # [valence, arousal, tension, clarity]
    
    # Combine all features
    features = {
        **basic,
        **advanced,
        "quality_score": quality_score,
        "emotion_seed": emotion_seed,
        "sample_rate": sr,
        "duration": len(y_mono) / sr,
        "num_channels": y.shape[0] if y.ndim > 1 else 1,
    }
    
    return features
