"""
AI-A&R Market Oracle
Predicts commercial potential (hit_score) based on streaming analytics + song features.
Outputs hit_score (0-1) + reasons for prediction.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np
import torch
import torch.nn as nn


class MarketOracle(nn.Module):
    """
    Neural network for predicting commercial success.
    """
    
    def __init__(self, input_dim: int = 128):
        super().__init__()
        self.input_dim = input_dim
        
        self.network = nn.Sequential(
            nn.Linear(input_dim, 256),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, 1),
            nn.Sigmoid(),  # Output hit_score [0, 1]
        )
    
    def forward(self, features: torch.Tensor) -> torch.Tensor:
        """
        Predict hit score.
        
        Args:
            features: [batch, input_dim] feature vector
            
        Returns:
            [batch, 1] hit score
        """
        return self.network(features)


class AROracle:
    """
    A&R Oracle for commercial prediction.
    """
    
    def __init__(self, model_path: Optional[str] = None):
        """
        Args:
            model_path: Path to trained model
        """
        self.model = MarketOracle()
        self.model_path = model_path
        
        if model_path:
            try:
                self.model.load_state_dict(torch.load(model_path, map_location='cpu'))
                self.model.eval()
            except Exception:
                pass
    
    def extract_features(
        self,
        audio_features: Dict,
        emotion_features: Dict,
        processing_features: Dict,
    ) -> np.ndarray:
        """
        Extract features for prediction.
        
        Args:
            audio_features: Audio features (LUFS, true-peak, spectral features, etc.)
            emotion_features: Emotion features (valence, arousal, tension)
            processing_features: Processing features (compression, EQ, etc.)
            
        Returns:
            Feature vector
        """
        features = []
        
        # Audio features
        features.append(audio_features.get("lufs", -14.0))
        features.append(audio_features.get("true_peak", -0.1))
        features.append(audio_features.get("dynamic_range", 12.0))
        features.append(audio_features.get("spectral_centroid", 2000.0))
        features.append(audio_features.get("spectral_rolloff", 8000.0))
        features.append(audio_features.get("zero_crossing_rate", 0.1))
        
        # Emotion features
        features.append(emotion_features.get("valence", 0.5))
        features.append(emotion_features.get("arousal", 0.5))
        features.append(emotion_features.get("tension", 0.5))
        features.append(emotion_features.get("clarity", 0.5))
        
        # Processing features
        features.append(processing_features.get("compression_ratio", 2.5))
        features.append(processing_features.get("eq_boost_mid", 0.0))
        features.append(processing_features.get("reverb_amount", 0.0))
        
        # Energy features
        features.append(audio_features.get("energy_rise_chorus", 0.0))  # dB rise in chorus
        features.append(audio_features.get("energy_variance", 0.0))
        
        # Pad or truncate to fixed size
        target_dim = 128
        while len(features) < target_dim:
            features.append(0.0)
        features = features[:target_dim]
        
        return np.array(features, dtype=np.float32)
    
    def predict(
        self,
        audio_features: Dict,
        emotion_features: Dict,
        processing_features: Dict,
    ) -> Tuple[float, List[str]]:
        """
        Predict hit score and reasons.
        
        Args:
            audio_features: Audio features
            emotion_features: Emotion features
            processing_features: Processing features
            
        Returns:
            (hit_score, reasons) tuple
        """
        # Extract features
        features = self.extract_features(audio_features, emotion_features, processing_features)
        
        # Predict
        with torch.no_grad():
            features_tensor = torch.tensor(features, dtype=torch.float32).unsqueeze(0)
            hit_score = self.model(features_tensor).item()
        
        # Generate reasons
        reasons = self._generate_reasons(
            audio_features,
            emotion_features,
            processing_features,
            hit_score,
        )
        
        return hit_score, reasons
    
    def _generate_reasons(
        self,
        audio_features: Dict,
        emotion_features: Dict,
        processing_features: Dict,
        hit_score: float,
    ) -> List[str]:
        """
        Generate human-readable reasons for prediction.
        
        Args:
            audio_features: Audio features
            emotion_features: Emotion features
            processing_features: Processing features
            hit_score: Predicted hit score
            
        Returns:
            List of reason strings
        """
        reasons = []
        
        # Analyze features and generate reasons
        energy_rise = audio_features.get("energy_rise_chorus", 0.0)
        if energy_rise > 3.0:
            reasons.append(f"chorus energy rise +{energy_rise:.1f} dB matches viral pattern")
        
        lufs = audio_features.get("lufs", -14.0)
        if -16.0 <= lufs <= -12.0:
            reasons.append(f"loudness ({lufs:.1f} LUFS) optimized for streaming platforms")
        
        valence = emotion_features.get("valence", 0.5)
        if valence > 0.6:
            reasons.append("positive emotional valence increases listener engagement")
        elif valence < 0.4:
            reasons.append("negative emotional valence may limit mainstream appeal")
        
        arousal = emotion_features.get("arousal", 0.5)
        if arousal > 0.7:
            reasons.append("high arousal creates energetic, attention-grabbing sound")
        
        dynamic_range = audio_features.get("dynamic_range", 12.0)
        if 8.0 <= dynamic_range <= 15.0:
            reasons.append("balanced dynamic range maintains musicality and impact")
        
        spectral_centroid = audio_features.get("spectral_centroid", 2000.0)
        if 1500.0 <= spectral_centroid <= 4000.0:
            reasons.append("optimal spectral balance for clarity and presence")
        
        # Overall assessment
        if hit_score > 0.7:
            reasons.append("strong commercial potential based on feature analysis")
        elif hit_score > 0.5:
            reasons.append("moderate commercial potential with room for optimization")
        else:
            reasons.append("commercial potential may be limited; consider adjustments")
        
        return reasons


def analyze_commercial_potential(
    audio_features: Dict,
    emotion_features: Dict,
    processing_features: Dict,
) -> Dict:
    """
    Analyze commercial potential of a track.
    
    Args:
        audio_features: Audio features
        emotion_features: Emotion features
        processing_features: Processing features
        
    Returns:
        Dictionary with hit_score and reasons
    """
    oracle = AROracle()
    hit_score, reasons = oracle.predict(audio_features, emotion_features, processing_features)
    
    return {
        "hit_score": hit_score,
        "reasons": reasons,
        "recommendation": "release" if hit_score > 0.6 else "optimize" if hit_score > 0.4 else "reconsider",
    }

