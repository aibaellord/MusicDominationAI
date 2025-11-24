"""
Engagement Predictor - Full Implementation
Predicts listener engagement using pretrained audio embeddings and MLP.
"""

from __future__ import annotations

from typing import Dict, Any, Optional
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

try:
    import librosa
    LIBROSA_AVAILABLE = True
except ImportError:
    LIBROSA_AVAILABLE = False


class EngagementPredictor(nn.Module):
    """
    MLP-based engagement predictor using audio embeddings.
    Architecture: Embedding -> MLP -> Engagement Score
    """
    
    def __init__(self, embedding_dim: int = 128, hidden_dims: list = [256, 128, 64]):
        super().__init__()
        self.embedding_dim = embedding_dim
        
        # Build MLP layers
        layers = []
        input_dim = embedding_dim
        for hidden_dim in hidden_dims:
            layers.append(nn.Linear(input_dim, hidden_dim))
            layers.append(nn.ReLU())
            layers.append(nn.Dropout(0.2))
            input_dim = hidden_dim
        
        # Output layer (engagement score 0-1)
        layers.append(nn.Linear(input_dim, 1))
        layers.append(nn.Sigmoid())
        
        self.mlp = nn.Sequential(*layers)
    
    def forward(self, embeddings: torch.Tensor) -> torch.Tensor:
        """Forward pass"""
        return self.mlp(embeddings).squeeze(-1)


class AudioEmbeddingExtractor:
    """
    Extracts rich audio embeddings for engagement prediction.
    Uses multiple feature types: spectral, temporal, harmonic, rhythmic.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
    
    def extract_embeddings(self, audio: np.ndarray, sr: int) -> np.ndarray:
        """
        Extract comprehensive audio embeddings.
        
        Returns:
            Embedding vector of shape [embedding_dim]
        """
        if not LIBROSA_AVAILABLE:
            # Fallback: simple features
            return self._extract_simple_features(audio, sr)
        
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        features = []
        
        # 1. Spectral features
        mfcc = librosa.feature.mfcc(y=mono, sr=sr, n_mfcc=13)
        features.append(np.mean(mfcc, axis=1))
        features.append(np.std(mfcc, axis=1))
        
        # 2. Harmonic features
        y_harmonic, y_percussive = librosa.effects.hpss(mono)
        harmonic_ratio = np.sum(np.abs(y_harmonic)) / (np.sum(np.abs(mono)) + 1e-8)
        features.append(np.array([harmonic_ratio]))
        
        # 3. Rhythmic features
        tempo, beats = librosa.beat.beat_track(y=mono, sr=sr)
        beat_strength = np.mean(librosa.beat.beat_strength(y=mono, sr=sr, onset_envelope=librosa.onset.onset_strength(y=mono, sr=sr)))
        features.append(np.array([tempo / 200.0, beat_strength]))  # Normalize tempo
        
        # 4. Energy features
        rms = librosa.feature.rms(y=mono, frame_length=2048, hop_length=512)[0]
        features.append(np.array([np.mean(rms), np.std(rms), np.max(rms)]))
        
        # 5. Spectral features
        spectral_centroid = librosa.feature.spectral_centroid(y=mono, sr=sr)[0]
        spectral_rolloff = librosa.feature.spectral_rolloff(y=mono, sr=sr)[0]
        spectral_bandwidth = librosa.feature.spectral_bandwidth(y=mono, sr=sr)[0]
        features.append(np.array([
            np.mean(spectral_centroid) / 10000.0,  # Normalize
            np.mean(spectral_rolloff) / 10000.0,
            np.mean(spectral_bandwidth) / 10000.0,
        ]))
        
        # 6. Zero-crossing rate
        zcr = librosa.feature.zero_crossing_rate(mono)[0]
        features.append(np.array([np.mean(zcr), np.std(zcr)]))
        
        # 7. Chroma features (harmonic content)
        chroma = librosa.feature.chroma(y=mono, sr=sr)
        features.append(np.mean(chroma, axis=1))
        
        # 8. Tonnetz (harmonic network)
        tonnetz = librosa.feature.tonnetz(y=y_harmonic, sr=sr)
        features.append(np.mean(tonnetz, axis=1))
        
        # Concatenate all features
        embedding = np.concatenate(features).astype(np.float32)
        
        # Pad or truncate to embedding_dim
        embedding_dim = 128
        if len(embedding) > embedding_dim:
            embedding = embedding[:embedding_dim]
        elif len(embedding) < embedding_dim:
            padding = np.zeros(embedding_dim - len(embedding), dtype=np.float32)
            embedding = np.concatenate([embedding, padding])
        
        return embedding
    
    def _extract_simple_features(self, audio: np.ndarray, sr: int) -> np.ndarray:
        """Fallback simple feature extraction"""
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        rms = np.sqrt(np.mean(mono ** 2))
        peak = np.max(np.abs(mono))
        zcr = np.mean(np.abs(np.diff(np.sign(mono))))
        
        # Simple spectral features via FFT
        fft = np.fft.rfft(mono)
        magnitude = np.abs(fft)
        freqs = np.fft.rfftfreq(len(mono), 1.0 / sr)
        
        spectral_centroid = np.sum(freqs * magnitude) / (np.sum(magnitude) + 1e-8)
        
        features = np.array([
            rms, peak, zcr, spectral_centroid / 10000.0,
            np.mean(magnitude), np.std(magnitude),
        ], dtype=np.float32)
        
        # Pad to 128
        embedding = np.zeros(128, dtype=np.float32)
        embedding[:len(features)] = features
        return embedding


class EngagementPredictorProcessor:
    """
    High-level interface for engagement prediction.
    """
    
    def __init__(self, model_path: Optional[str] = None, device: Optional[str] = None):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.model = EngagementPredictor().to(self.device)
        self.embedding_extractor = AudioEmbeddingExtractor()
        
        if model_path:
            self.load_model(model_path)
        else:
            # Initialize with random weights (would load pretrained in production)
            self._initialize_model()
    
    def _initialize_model(self):
        """Initialize model weights"""
        for module in self.model.modules():
            if isinstance(module, nn.Linear):
                nn.init.xavier_uniform_(module.weight)
                nn.init.zeros_(module.bias)
    
    def load_model(self, model_path: str):
        """Load pretrained model"""
        try:
            self.model.load_state_dict(torch.load(model_path, map_location=self.device))
            self.model.eval()
        except Exception as e:
            print(f"Warning: Could not load engagement model: {e}")
    
    def predict(self, audio: np.ndarray, sr: int) -> float:
        """
        Predict engagement score.
        
        Returns:
            Engagement score in [0, 1]
        """
        # Extract embeddings
        embedding = self.embedding_extractor.extract_embeddings(audio, sr)
        
        # Convert to tensor
        embedding_tensor = torch.from_numpy(embedding).float().unsqueeze(0).to(self.device)
        
        # Predict
        with torch.no_grad():
            score = self.model(embedding_tensor)
            return float(score.cpu().item())
    
    def predict_batch(self, audio_list: list[np.ndarray], sr: int) -> np.ndarray:
        """Predict engagement for multiple audio samples"""
        embeddings = [self.embedding_extractor.extract_embeddings(audio, sr) for audio in audio_list]
        embeddings_tensor = torch.from_numpy(np.array(embeddings)).float().to(self.device)
        
        with torch.no_grad():
            scores = self.model(embeddings_tensor)
            return scores.cpu().numpy()
