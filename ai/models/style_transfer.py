"""
Neural Style Transfer for Audio
Apply characteristics of reference tracks to target audio.
"""

from __future__ import annotations

from typing import Optional, Dict, Any
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F


class AudioStyleTransfer(nn.Module):
    """
    Neural style transfer for audio.
    Extracts style from reference and applies to target.
    """
    
    def __init__(self, feature_dim: int = 128):
        super().__init__()
        self.feature_dim = feature_dim
        
        # Feature extractor (spectral features)
        self.feature_extractor = nn.Sequential(
            nn.Conv1d(1, 32, kernel_size=7, stride=2, padding=3),
            nn.ReLU(),
            nn.Conv1d(32, 64, kernel_size=5, stride=2, padding=2),
            nn.ReLU(),
            nn.Conv1d(64, 128, kernel_size=3, stride=2, padding=1),
            nn.ReLU(),
            nn.AdaptiveAvgPool1d(feature_dim),
        )
        
        # Style encoder
        self.style_encoder = nn.Sequential(
            nn.Linear(feature_dim, feature_dim * 2),
            nn.ReLU(),
            nn.Linear(feature_dim * 2, feature_dim),
        )
        
        # Content encoder
        self.content_encoder = nn.Sequential(
            nn.Linear(feature_dim, feature_dim),
            nn.ReLU(),
        )
        
        # Style transfer decoder
        self.decoder = nn.Sequential(
            nn.Linear(feature_dim * 2, feature_dim * 2),
            nn.ReLU(),
            nn.Linear(feature_dim * 2, feature_dim),
            nn.ReLU(),
        )
    
    def extract_style(self, reference_audio: torch.Tensor) -> torch.Tensor:
        """Extract style features from reference audio"""
        features = self.feature_extractor(reference_audio.unsqueeze(1))
        features = features.squeeze(-1)  # [batch, feature_dim]
        style = self.style_encoder(features)
        return style
    
    def extract_content(self, target_audio: torch.Tensor) -> torch.Tensor:
        """Extract content features from target audio"""
        features = self.feature_extractor(target_audio.unsqueeze(1))
        features = features.squeeze(-1)
        content = self.content_encoder(features)
        return content
    
    def forward(self, target_audio: torch.Tensor, reference_audio: torch.Tensor) -> torch.Tensor:
        """
        Apply style from reference to target.
        
        Args:
            target_audio: [batch, samples] target audio
            reference_audio: [batch, samples] reference audio
            
        Returns:
            Stylized features [batch, feature_dim]
        """
        style = self.extract_style(reference_audio)
        content = self.extract_content(target_audio)
        
        # Combine style and content
        combined = torch.cat([content, style], dim=1)
        stylized = self.decoder(combined)
        
        return stylized


class StyleTransferProcessor:
    """
    High-level interface for audio style transfer.
    """
    
    def __init__(self, device: Optional[str] = None):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.model = AudioStyleTransfer().to(self.device)
        self._load_model()
    
    def _load_model(self):
        """Load pretrained model (stub)"""
        # In production, load from model registry
        pass
    
    def extract_style_features(self, reference_audio: np.ndarray, sr: int) -> Dict[str, np.ndarray]:
        """
        Extract style features from reference track.
        
        Returns:
            Dict with style features (spectral, temporal, etc.)
        """
        import librosa
        
        # Extract comprehensive features
        mfcc = librosa.feature.mfcc(y=reference_audio, sr=sr, n_mfcc=13)
        spectral_centroid = librosa.feature.spectral_centroid(y=reference_audio, sr=sr)[0]
        spectral_rolloff = librosa.feature.spectral_rolloff(y=reference_audio, sr=sr)[0]
        zero_crossing_rate = librosa.feature.zero_crossing_rate(reference_audio)[0]
        tempo, beats = librosa.beat.beat_track(y=reference_audio, sr=sr)
        
        # Convert to tensor and extract neural features
        audio_tensor = torch.from_numpy(reference_audio[:sr * 10]).float().unsqueeze(0).to(self.device)  # 10 seconds
        with torch.no_grad():
            style_features = self.model.extract_style(audio_tensor)
            style_np = style_features.cpu().numpy()[0]
        
        return {
            "neural_style": style_np,
            "mfcc_mean": np.mean(mfcc, axis=1),
            "spectral_centroid_mean": float(np.mean(spectral_centroid)),
            "spectral_rolloff_mean": float(np.mean(spectral_rolloff)),
            "zcr_mean": float(np.mean(zero_crossing_rate)),
            "tempo": float(tempo),
        }
    
    def apply_style(
        self,
        target_audio: np.ndarray,
        style_features: Dict[str, np.ndarray],
        strength: float = 0.5,
        sr: int = 44100,
    ) -> np.ndarray:
        """
        Apply style features to target audio.
        
        Args:
            target_audio: Target audio to stylize
            style_features: Style features from extract_style_features
            strength: Style transfer strength (0.0-1.0)
            sr: Sample rate
            
        Returns:
            Stylized audio
        """
        # For now, apply style through EQ and compression matching
        # In production, this would use the full neural decoder
        
        import librosa
        from dsp.eq import apply_parametric_eq
        from dsp.compression import adaptive_compress
        
        # Match spectral characteristics
        target_mfcc = librosa.feature.mfcc(y=target_audio, sr=sr, n_mfcc=13)
        target_mfcc_mean = np.mean(target_mfcc, axis=1)
        style_mfcc = style_features["mfcc_mean"]
        
        # Compute EQ adjustments
        mfcc_diff = style_mfcc - target_mfcc_mean
        # Convert MFCC differences to EQ bands (simplified)
        eq_bands = []
        for i, diff in enumerate(mfcc_diff[:8]):  # Use first 8 MFCCs
            if abs(diff) > 0.1:
                freq = 200 * (2 ** i)  # Approximate frequency mapping
                gain_db = float(diff * 3.0 * strength)  # Scale and apply strength
                eq_bands.append({"f0": freq, "q": 1.0, "gain_db": gain_db})
        
        # Apply EQ
        if eq_bands:
            target_audio = apply_parametric_eq(target_audio, sr, eq_bands)
        
        # Match compression characteristics (simplified)
        # In production, would use more sophisticated matching
        
        return target_audio

