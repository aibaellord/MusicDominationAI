"""
Hyper-personalized Sound DNA
Artist embedding from every past mix, interpolate between artist DNA and target genre.
Instant "you-but-better" baseline.
"""

from __future__ import annotations

import json
import os
from typing import Dict, List, Optional

import numpy as np
import torch
import torch.nn as nn

from ai.identity.dna_fingerprint import DNAFingerprint


class ArtistDNA:
    """
    Hyper-personalized sound DNA for artists.
    """
    
    def __init__(self, embedding_dim: int = 128):
        self.embedding_dim = embedding_dim
        self.dna_fingerprint = DNAFingerprint(embedding_dim=embedding_dim)
        self.artist_embeddings: Dict[str, np.ndarray] = {}
        self.genre_embeddings: Dict[str, np.ndarray] = {}
    
    def learn_artist_dna(
        self,
        artist_id: str,
        mix_history: List[Dict],
    ) -> np.ndarray:
        """
        Learn artist DNA from mix history.
        
        Args:
            artist_id: Artist identifier
            mix_history: List of past mix configurations
            
        Returns:
            Artist DNA embedding
        """
        # Aggregate embeddings from all mixes
        embeddings = []
        
        for mix in mix_history:
            audio_features = mix.get("audio_features", {})
            processing_history = mix.get("processing_history", [])
            
            # Create fingerprint
            fingerprint = self.dna_fingerprint.create_fingerprint(
                f"{artist_id}_mix_{len(embeddings)}",
                audio_features,
                processing_history,
            )
            embeddings.append(fingerprint)
        
        # Average embeddings
        if len(embeddings) > 0:
            artist_dna = np.mean(embeddings, axis=0)
        else:
            # Default embedding
            artist_dna = np.random.randn(self.embedding_dim).astype(np.float32)
        
        self.artist_embeddings[artist_id] = artist_dna
        return artist_dna
    
    def get_artist_dna(self, artist_id: str) -> Optional[np.ndarray]:
        """Get artist DNA embedding."""
        return self.artist_embeddings.get(artist_id)
    
    def set_genre_fingerprint(
        self,
        genre: str,
        embedding: np.ndarray,
    ):
        """Set genre fingerprint."""
        self.genre_embeddings[genre] = embedding
    
    def interpolate_dna(
        self,
        artist_id: str,
        target_genre: str,
        alpha: float = 0.5,
    ) -> np.ndarray:
        """
        Interpolate between artist DNA and target genre.
        
        Args:
            artist_id: Artist identifier
            target_genre: Target genre
            alpha: Interpolation factor (0 = pure artist, 1 = pure genre)
            
        Returns:
            Interpolated DNA
        """
        artist_dna = self.get_artist_dna(artist_id)
        genre_dna = self.genre_embeddings.get(target_genre)
        
        if artist_dna is None:
            # Use default if artist DNA not available
            artist_dna = np.random.randn(self.embedding_dim).astype(np.float32)
        
        if genre_dna is None:
            # Use default genre DNA
            genre_dna = np.random.randn(self.embedding_dim).astype(np.float32)
        
        # Interpolate
        interpolated = (1.0 - alpha) * artist_dna + alpha * genre_dna
        
        return interpolated.astype(np.float32)
    
    def create_baseline_config(
        self,
        artist_id: str,
        target_genre: str,
        alpha: float = 0.3,
    ) -> Dict:
        """
        Create "you-but-better" baseline configuration.
        
        Args:
            artist_id: Artist identifier
            target_genre: Target genre
            alpha: Genre influence (0-1)
            
        Returns:
            Baseline processing configuration
        """
        # Get interpolated DNA
        dna = self.interpolate_dna(artist_id, target_genre, alpha)
        
        # Condition processing parameters on DNA
        base_params = {
            "compression_ratio": 2.5,
            "compression_threshold": -12.0,
            "eq_gain": 0.0,
            "reverb_amount": 0.0,
        }
        
        conditioned = self.dna_fingerprint.condition_on_fingerprint(
            dna,
            base_params,
            strength=0.7,
        )
        
        return conditioned
    
    def save_embeddings(self, path: str):
        """Save artist embeddings."""
        data = {
            "artist_embeddings": {
                artist_id: embedding.tolist()
                for artist_id, embedding in self.artist_embeddings.items()
            },
            "genre_embeddings": {
                genre: embedding.tolist()
                for genre, embedding in self.genre_embeddings.items()
            },
        }
        
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load_embeddings(self, path: str):
        """Load artist embeddings."""
        if os.path.exists(path):
            with open(path, 'r') as f:
                data = json.load(f)
                self.artist_embeddings = {
                    artist_id: np.array(embedding, dtype=np.float32)
                    for artist_id, embedding in data.get("artist_embeddings", {}).items()
                }
                self.genre_embeddings = {
                    genre: np.array(embedding, dtype=np.float32)
                    for genre, embedding in data.get("genre_embeddings", {}).items()
                }

