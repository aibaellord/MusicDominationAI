"""
Module 1.9: Enhanced Take Classifier
CNN + Transformer for quality + emotion prediction
"""

from __future__ import annotations

from typing import Dict, Any, Optional
import numpy as np
import torch
import torch.nn as nn
import logging

from ai.models.take_classifier import TakeClassifier

logger = logging.getLogger(__name__)


class EnhancedTakeClassifier:
    """
    Enhanced take classifier with emotion prediction.
    Combines CNN for quality assessment with Transformer for emotion.
    """
    
    def __init__(self, model_path: Optional[str] = None):
        self.quality_classifier = TakeClassifier.load_default()
        self.emotion_model = None
        self._load_emotion_model()
    
    def _load_emotion_model(self):
        """Load emotion prediction model"""
        try:
            from ai.models.emotion_model import EmotionModel
            self.emotion_model = EmotionModel()
            logger.info("Emotion model loaded")
        except Exception as e:
            logger.warning(f"Emotion model not available: {e}")
            self.emotion_model = None
    
    def classify_take(
        self,
        audio: np.ndarray,
        sr: int,
        features: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Classify take quality and emotion.
        
        Returns:
            Dictionary with 'quality_score', 'snr', 'emotion_seed'
        """
        # Extract features if not provided
        if features is None:
            features = self._extract_features(audio, sr)
        
        # Predict quality
        quality_score = self.quality_classifier.predict_quality(features)
        snr = self.quality_classifier.predict_snr(features)
        
        # Predict emotion
        emotion_seed = self._predict_emotion(audio, sr, features)
        
        return {
            'quality_score': float(quality_score),
            'snr': float(snr),
            'emotion_seed': emotion_seed,
            'features': features,
        }
    
    def _extract_features(
        self,
        audio: np.ndarray,
        sr: int,
    ) -> Dict[str, Any]:
        """Extract features for classification"""
        import librosa
        
        if audio.ndim > 1:
            audio = np.mean(audio, axis=0)
        
        # Mel spectrogram
        mel = librosa.feature.melspectrogram(
            y=audio,
            sr=sr,
            n_mels=128,
        )
        
        # Additional features
        rms = librosa.feature.rms(y=audio)[0]
        spectral_centroid = librosa.feature.spectral_centroid(y=audio, sr=sr)[0]
        zero_crossing_rate = librosa.feature.zero_crossing_rate(audio)[0]
        
        return {
            'mel': mel,
            'rms': rms,
            'spectral_centroid': spectral_centroid,
            'zero_crossing_rate': zero_crossing_rate,
        }
    
    def _predict_emotion(
        self,
        audio: np.ndarray,
        sr: int,
        features: Dict[str, Any],
    ) -> np.ndarray:
        """Predict emotion vector"""
        if self.emotion_model is None:
            # Fallback: simple emotion estimate
            return self._simple_emotion_estimate(audio, sr, features)
        
        try:
            # Use emotion model
            emotion = self.emotion_model.predict(audio, sr)
            return emotion
        except Exception as e:
            logger.warning(f"Emotion prediction failed: {e}")
            return self._simple_emotion_estimate(audio, sr, features)
    
    def _simple_emotion_estimate(
        self,
        audio: np.ndarray,
        sr: int,
        features: Dict[str, Any],
    ) -> np.ndarray:
        """Simple emotion estimation from features"""
        # Simple heuristic-based emotion
        rms = features.get('rms', np.array([0.5]))
        spectral_centroid = features.get('spectral_centroid', np.array([2000.0]))
        
        # Valence: based on brightness (spectral centroid)
        valence = np.clip((np.mean(spectral_centroid) - 1000) / 2000, 0, 1)
        
        # Arousal: based on energy (RMS)
        arousal = np.clip(np.mean(rms) * 2, 0, 1)
        
        # Tension: based on variance
        tension = np.clip(np.std(rms) * 2, 0, 1)
        
        # Energy: based on RMS
        energy = np.clip(np.mean(rms) * 1.5, 0, 1)
        
        return np.array([valence, arousal, tension, energy], dtype=np.float32)







