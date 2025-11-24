"""
Generative Identity Layer
Musical DNA fingerprint: embedding vector per project/artist.
Conditions all future renders on this vector to maintain unique sound identity.
"""

from __future__ import annotations

import json
import os
from typing import Dict, List, Optional

import numpy as np
import torch
import torch.nn as nn


class IdentityEncoder(nn.Module):
    """
    Encodes audio/project to identity embedding.
    """
    
    def __init__(self, embedding_dim: int = 128):
        super().__init__()
        self.embedding_dim = embedding_dim
        
        # Simple encoder (would be more sophisticated in production)
        self.encoder = nn.Sequential(
            nn.Linear(256, 512),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(512, 256),
            nn.ReLU(),
            nn.Linear(256, embedding_dim),
        )
    
    def forward(self, features: torch.Tensor) -> torch.Tensor:
        """
        Encode features to identity embedding.
        
        Args:
            features: [batch, 256] feature vector
            
        Returns:
            [batch, embedding_dim] identity embedding
        """
        return self.encoder(features)


class DNAFingerprint:
    """
    Musical DNA fingerprint for projects/artists.
    """
    
    def __init__(
        self,
        embedding_dim: int = 128,
        fingerprint_path: Optional[str] = None,
    ):
        """
        Args:
            embedding_dim: Dimension of identity embedding
            fingerprint_path: Path to fingerprint file
        """
        self.embedding_dim = embedding_dim
        self.fingerprint_path = fingerprint_path or "configs/project_fingerprint.json"
        self.encoder = IdentityEncoder(embedding_dim)
        self.fingerprints = {}  # project_id -> embedding
    
    def extract_features(
        self,
        audio_features: Dict,
        processing_history: List[Dict],
    ) -> np.ndarray:
        """
        Extract features for identity encoding.
        
        Args:
            audio_features: Audio features
            processing_history: History of processing steps
            
        Returns:
            Feature vector
        """
        features = []
        
        # Audio characteristics
        features.append(audio_features.get("spectral_centroid", 2000.0) / 10000.0)
        features.append(audio_features.get("spectral_rolloff", 8000.0) / 20000.0)
        features.append(audio_features.get("zero_crossing_rate", 0.1))
        features.append(audio_features.get("mfcc_mean", 0.0))
        features.append(audio_features.get("chroma_mean", 0.0))
        
        # Processing characteristics
        if processing_history:
            avg_comp_ratio = np.mean([p.get("compression_ratio", 2.5) for p in processing_history])
            avg_eq_boost = np.mean([p.get("eq_boost", 0.0) for p in processing_history])
            features.append(avg_comp_ratio / 20.0)
            features.append(avg_eq_boost / 12.0)
        else:
            features.extend([0.0, 0.0])
        
        # Pad to fixed size
        target_dim = 256
        while len(features) < target_dim:
            features.append(0.0)
        features = features[:target_dim]
        
        return np.array(features, dtype=np.float32)
    
    def create_fingerprint(
        self,
        project_id: str,
        audio_features: Dict,
        processing_history: List[Dict],
    ) -> np.ndarray:
        """
        Create DNA fingerprint for project.
        
        Args:
            project_id: Project identifier
            audio_features: Audio features
            processing_history: Processing history
            
        Returns:
            Identity embedding vector
        """
        # Extract features
        features = self.extract_features(audio_features, processing_history)
        
        # Encode to embedding
        with torch.no_grad():
            features_tensor = torch.tensor(features, dtype=torch.float32).unsqueeze(0)
            embedding = self.encoder(features_tensor).squeeze(0).numpy()
        
        # Store fingerprint
        self.fingerprints[project_id] = embedding
        
        return embedding
    
    def get_fingerprint(self, project_id: str) -> Optional[np.ndarray]:
        """Get fingerprint for project."""
        return self.fingerprints.get(project_id)
    
    def condition_on_fingerprint(
        self,
        embedding: np.ndarray,
        processing_params: Dict,
        strength: float = 0.5,
    ) -> Dict:
        """
        Condition processing parameters on identity fingerprint.
        
        Args:
            embedding: Identity embedding
            processing_params: Base processing parameters
            strength: Conditioning strength (0-1)
            
        Returns:
            Conditioned processing parameters
        """
        # Use embedding to adjust parameters
        # (simplified - would use more sophisticated conditioning)
        
        conditioned = processing_params.copy()
        
        # Adjust compression based on embedding
        comp_adjust = embedding[0] * strength * 2.0  # -1 to 1 range
        if "compression_ratio" in conditioned:
            conditioned["compression_ratio"] = np.clip(
                conditioned["compression_ratio"] + comp_adjust,
                1.0, 20.0
            )
        
        # Adjust EQ based on embedding
        eq_adjust = embedding[1] * strength * 3.0
        if "eq_boost" in conditioned:
            conditioned["eq_boost"] = np.clip(
                conditioned["eq_boost"] + eq_adjust,
                -12.0, 12.0
            )
        
        return conditioned
    
    def interpolate_fingerprints(
        self,
        fingerprint1: np.ndarray,
        fingerprint2: np.ndarray,
        alpha: float = 0.5,
    ) -> np.ndarray:
        """
        Interpolate between two fingerprints.
        
        Args:
            fingerprint1: First fingerprint
            fingerprint2: Second fingerprint
            alpha: Interpolation factor (0-1)
            
        Returns:
            Interpolated fingerprint
        """
        return (1.0 - alpha) * fingerprint1 + alpha * fingerprint2
    
    def save_fingerprints(self, path: Optional[str] = None):
        """Save fingerprints to file."""
        if path is None:
            path = self.fingerprint_path
        
        os.makedirs(os.path.dirname(path), exist_ok=True)
        
        data = {
            project_id: embedding.tolist()
            for project_id, embedding in self.fingerprints.items()
        }
        
        with open(path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_fingerprints(self, path: Optional[str] = None):
        """Load fingerprints from file."""
        if path is None:
            path = self.fingerprint_path
        
        if os.path.exists(path):
            with open(path, 'r') as f:
                data = json.load(f)
                self.fingerprints = {
                    project_id: np.array(embedding, dtype=np.float32)
                    for project_id, embedding in data.items()
                }

