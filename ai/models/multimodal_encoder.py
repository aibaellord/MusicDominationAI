"""
Multi-Modal AI - Context-Aware Intelligence
Combine audio with lyrics, visual, and contextual information for deeper understanding.
"""

from __future__ import annotations

from typing import Dict, Any, Optional, List, Tuple
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F


class AudioEncoder(nn.Module):
    """Encoder for audio features"""
    
    def __init__(self, input_dim: int = 128, output_dim: int = 256):
        super().__init__()
        self.encoder = nn.Sequential(
            nn.Linear(input_dim, 256),
            nn.ReLU(),
            nn.Linear(256, output_dim),
            nn.ReLU(),
        )
    
    def forward(self, audio_features: torch.Tensor) -> torch.Tensor:
        """Encode audio features"""
        return self.encoder(audio_features)


class LyricsEncoder(nn.Module):
    """Encoder for lyrics using transformer"""
    
    def __init__(self, vocab_size: int = 10000, embed_dim: int = 256, output_dim: int = 256):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, embed_dim)
        self.transformer = nn.TransformerEncoder(
            nn.TransformerEncoderLayer(embed_dim, nhead=8, dim_feedforward=512),
            num_layers=4,
        )
        self.proj = nn.Linear(embed_dim, output_dim)
    
    def forward(self, lyrics_ids: torch.Tensor) -> torch.Tensor:
        """
        Encode lyrics.
        
        Args:
            lyrics_ids: [batch, seq_len] token IDs
            
        Returns:
            [batch, output_dim] lyrics embedding
        """
        # Embed
        embedded = self.embedding(lyrics_ids)
        
        # Transformer
        encoded = self.transformer(embedded.transpose(0, 1)).transpose(0, 1)
        
        # Pool (mean)
        pooled = encoded.mean(dim=1)
        
        # Project
        output = self.proj(pooled)
        
        return output


class VisualEncoder(nn.Module):
    """Encoder for visual features (album art, videos)"""
    
    def __init__(self, input_dim: int = 2048, output_dim: int = 256):
        super().__init__()
        # Assume input is pre-extracted visual features (e.g., from ResNet)
        self.encoder = nn.Sequential(
            nn.Linear(input_dim, 512),
            nn.ReLU(),
            nn.Linear(512, output_dim),
            nn.ReLU(),
        )
    
    def forward(self, visual_features: torch.Tensor) -> torch.Tensor:
        """Encode visual features"""
        return self.encoder(visual_features)


class ContextEncoder(nn.Module):
    """Encoder for contextual information (genre, artist, mood, etc.)"""
    
    def __init__(self, context_dim: int = 50, output_dim: int = 256):
        super().__init__()
        self.encoder = nn.Sequential(
            nn.Linear(context_dim, 128),
            nn.ReLU(),
            nn.Linear(128, output_dim),
            nn.ReLU(),
        )
    
    def forward(self, context: torch.Tensor) -> torch.Tensor:
        """Encode context"""
        return self.encoder(context)


class MultiModalFusion(nn.Module):
    """Fuse multiple modalities with attention"""
    
    def __init__(
        self,
        audio_dim: int = 256,
        lyrics_dim: int = 256,
        visual_dim: int = 256,
        context_dim: int = 256,
        output_dim: int = 512,
    ):
        super().__init__()
        self.audio_dim = audio_dim
        self.lyrics_dim = lyrics_dim
        self.visual_dim = visual_dim
        self.context_dim = context_dim
        
        # Attention weights
        self.attention = nn.MultiheadAttention(
            embed_dim=output_dim,
            num_heads=8,
            batch_first=True,
        )
        
        # Projections
        self.audio_proj = nn.Linear(audio_dim, output_dim)
        self.lyrics_proj = nn.Linear(lyrics_dim, output_dim)
        self.visual_proj = nn.Linear(visual_dim, output_dim)
        self.context_proj = nn.Linear(context_dim, output_dim)
        
        # Fusion
        self.fusion = nn.Sequential(
            nn.Linear(output_dim * 4, output_dim * 2),
            nn.ReLU(),
            nn.Linear(output_dim * 2, output_dim),
        )
    
    def forward(
        self,
        audio: torch.Tensor,
        lyrics: Optional[torch.Tensor] = None,
        visual: Optional[torch.Tensor] = None,
        context: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """
        Fuse multiple modalities.
        
        Args:
            audio: [batch, audio_dim] audio features
            lyrics: [batch, lyrics_dim] lyrics features (optional)
            visual: [batch, visual_dim] visual features (optional)
            context: [batch, context_dim] context features (optional)
            
        Returns:
            [batch, output_dim] fused representation
        """
        # Project all modalities to same dimension
        audio_proj = self.audio_proj(audio)
        
        modalities = [audio_proj]
        
        if lyrics is not None:
            lyrics_proj = self.lyrics_proj(lyrics)
            modalities.append(lyrics_proj)
        
        if visual is not None:
            visual_proj = self.visual_proj(visual)
            modalities.append(visual_proj)
        
        if context is not None:
            context_proj = self.context_proj(context)
            modalities.append(context_proj)
        
        # Concatenate
        if len(modalities) == 1:
            # Only audio
            fused = audio_proj
        else:
            # Concatenate all
            concatenated = torch.cat(modalities, dim=1)
            fused = self.fusion(concatenated)
        
        return fused


class MultiModalModel(nn.Module):
    """Complete multi-modal model"""
    
    def __init__(
        self,
        audio_input_dim: int = 128,
        vocab_size: int = 10000,
        visual_input_dim: int = 2048,
        context_input_dim: int = 50,
        output_dim: int = 128,
    ):
        super().__init__()
        
        # Encoders
        self.audio_encoder = AudioEncoder(audio_input_dim, 256)
        self.lyrics_encoder = LyricsEncoder(vocab_size, 256, 256)
        self.visual_encoder = VisualEncoder(visual_input_dim, 256)
        self.context_encoder = ContextEncoder(context_input_dim, 256)
        
        # Fusion
        self.fusion = MultiModalFusion(
            audio_dim=256,
            lyrics_dim=256,
            visual_dim=256,
            context_dim=256,
            output_dim=512,
        )
        
        # Output
        self.output = nn.Sequential(
            nn.Linear(512, 256),
            nn.ReLU(),
            nn.Linear(256, output_dim),
        )
    
    def forward(
        self,
        audio_features: torch.Tensor,
        lyrics_ids: Optional[torch.Tensor] = None,
        visual_features: Optional[torch.Tensor] = None,
        context: Optional[torch.Tensor] = None,
    ) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            audio_features: [batch, audio_input_dim] audio features
            lyrics_ids: [batch, seq_len] lyrics token IDs (optional)
            visual_features: [batch, visual_input_dim] visual features (optional)
            context: [batch, context_input_dim] context (optional)
            
        Returns:
            [batch, output_dim] output
        """
        # Encode each modality
        audio_encoded = self.audio_encoder(audio_features)
        
        lyrics_encoded = None
        if lyrics_ids is not None:
            lyrics_encoded = self.lyrics_encoder(lyrics_ids)
        
        visual_encoded = None
        if visual_features is not None:
            visual_encoded = self.visual_encoder(visual_features)
        
        context_encoded = None
        if context is not None:
            context_encoded = self.context_encoder(context)
        
        # Fuse
        fused = self.fusion(audio_encoded, lyrics_encoded, visual_encoded, context_encoded)
        
        # Output
        output = self.output(fused)
        
        return output


class MultiModalProcessor:
    """High-level interface for multi-modal processing"""
    
    def __init__(
        self,
        model_path: Optional[str] = None,
        device: Optional[str] = None,
    ):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.model = MultiModalModel().to(self.device)
        
        if model_path:
            self.load_model(model_path)
    
    def load_model(self, path: str):
        """Load pretrained model"""
        try:
            self.model.load_state_dict(torch.load(path, map_location=self.device))
            self.model.eval()
        except Exception as e:
            print(f"Warning: Could not load multi-modal model: {e}")
    
    def process(
        self,
        audio_features: Dict[str, Any],
        lyrics: Optional[str] = None,
        visual_features: Optional[np.ndarray] = None,
        context: Optional[Dict[str, Any]] = None,
    ) -> np.ndarray:
        """
        Process multi-modal input.
        
        Args:
            audio_features: Audio features dict
            lyrics: Lyrics text (optional)
            visual_features: Visual features array (optional)
            context: Context dict (optional)
            
        Returns:
            Fused representation
        """
        # Prepare audio
        audio_vec = self._extract_audio_features(audio_features)
        audio_tensor = torch.from_numpy(audio_vec).float().unsqueeze(0).to(self.device)
        
        # Prepare lyrics
        lyrics_tensor = None
        if lyrics:
            lyrics_ids = self._tokenize_lyrics(lyrics)
            lyrics_tensor = torch.tensor([lyrics_ids], dtype=torch.long).to(self.device)
        
        # Prepare visual
        visual_tensor = None
        if visual_features is not None:
            visual_tensor = torch.from_numpy(visual_features).float().unsqueeze(0).to(self.device)
        
        # Prepare context
        context_tensor = None
        if context:
            context_vec = self._extract_context(context)
            context_tensor = torch.from_numpy(context_vec).float().unsqueeze(0).to(self.device)
        
        # Forward pass
        self.model.eval()
        with torch.no_grad():
            output = self.model(audio_tensor, lyrics_tensor, visual_tensor, context_tensor)
        
        return output[0].cpu().numpy()
    
    def _extract_audio_features(self, features: Dict[str, Any]) -> np.ndarray:
        """Extract audio features vector"""
        vec = []
        vec.append(features.get('quality_score', 0.5))
        emotion = features.get('emotion_seed', [0.5, 0.5, 0.5, 0.5])
        if isinstance(emotion, list):
            vec.extend(emotion)
        else:
            vec.extend(emotion.flatten()[:4])
        
        # Pad to 128
        vec_array = np.array(vec, dtype=np.float32)
        if len(vec_array) < 128:
            vec_array = np.pad(vec_array, (0, 128 - len(vec_array)))
        else:
            vec_array = vec_array[:128]
        
        return vec_array
    
    def _tokenize_lyrics(self, lyrics: str) -> List[int]:
        """Simple tokenization (in production, use proper tokenizer)"""
        # Simplified: character-level tokenization
        vocab = {chr(i): i % 10000 for i in range(256)}
        tokens = [vocab.get(c, 0) for c in lyrics[:100]]  # Limit to 100 chars
        return tokens
    
    def _extract_context(self, context: Dict[str, Any]) -> np.ndarray:
        """Extract context vector"""
        vec = []
        vec.append(float(context.get('genre_id', 0)) / 100.0)
        vec.append(float(context.get('mood_id', 0)) / 100.0)
        vec.append(float(context.get('energy', 0.5)))
        vec.append(float(context.get('valence', 0.5)))
        # Add more context features...
        
        # Pad to 50
        vec_array = np.array(vec, dtype=np.float32)
        if len(vec_array) < 50:
            vec_array = np.pad(vec_array, (0, 50 - len(vec_array)))
        else:
            vec_array = vec_array[:50]
        
        return vec_array

