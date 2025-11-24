"""
Motif Engine - Full Implementation
LSTM/Transformer-based motif generation and fractal variations.
"""

from __future__ import annotations

from typing import List, Optional, Dict, Any
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F


class MotifLSTM(nn.Module):
    """
    LSTM-based motif generator for sequential pattern generation.
    """
    
    def __init__(self, vocab_size: int = 128, embedding_dim: int = 64, hidden_dim: int = 128, num_layers: int = 2):
        super().__init__()
        self.vocab_size = vocab_size
        self.embedding_dim = embedding_dim
        self.hidden_dim = hidden_dim
        
        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.lstm = nn.LSTM(embedding_dim, hidden_dim, num_layers, batch_first=True, dropout=0.2)
        self.fc = nn.Linear(hidden_dim, vocab_size)
    
    def forward(self, x: torch.Tensor, hidden: Optional[tuple] = None) -> tuple[torch.Tensor, tuple]:
        """Forward pass"""
        embedded = self.embedding(x)
        lstm_out, hidden = self.lstm(embedded, hidden)
        output = self.fc(lstm_out)
        return output, hidden
    
    def generate(self, seed: torch.Tensor, length: int, temperature: float = 1.0) -> torch.Tensor:
        """Generate sequence from seed"""
        self.eval()
        generated = seed.clone()
        hidden = None
        
        with torch.no_grad():
            for _ in range(length - len(seed)):
                # Get last token
                last_token = generated[:, -1:]
                
                # Forward pass
                embedded = self.embedding(last_token)
                lstm_out, hidden = self.lstm(embedded, hidden)
                logits = self.fc(lstm_out[:, -1, :]) / temperature
                
                # Sample next token
                probs = F.softmax(logits, dim=-1)
                next_token = torch.multinomial(probs, 1)
                generated = torch.cat([generated, next_token], dim=1)
        
        return generated


class MotifTransformer(nn.Module):
    """
    Transformer-based motif generator with attention mechanisms.
    """
    
    def __init__(self, vocab_size: int = 128, d_model: int = 128, nhead: int = 8, num_layers: int = 4):
        super().__init__()
        self.vocab_size = vocab_size
        self.d_model = d_model
        
        self.embedding = nn.Embedding(vocab_size, d_model)
        self.pos_encoding = nn.Parameter(torch.randn(1000, d_model))  # Max sequence length
        
        encoder_layer = nn.TransformerEncoderLayer(d_model, nhead, dim_feedforward=512, dropout=0.1, batch_first=True)
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers)
        
        self.fc = nn.Linear(d_model, vocab_size)
    
    def forward(self, x: torch.Tensor, mask: Optional[torch.Tensor] = None) -> torch.Tensor:
        """Forward pass"""
        seq_len = x.size(1)
        embedded = self.embedding(x) + self.pos_encoding[:seq_len, :].unsqueeze(0)
        encoded = self.transformer(embedded, src_key_padding_mask=mask)
        output = self.fc(encoded)
        return output
    
    def generate(self, seed: torch.Tensor, length: int, temperature: float = 1.0) -> torch.Tensor:
        """Generate sequence from seed"""
        self.eval()
        generated = seed.clone()
        
        with torch.no_grad():
            for _ in range(length - len(seed[0])):
                # Forward pass
                output = self.forward(generated)
                logits = output[:, -1, :] / temperature
                
                # Sample next token
                probs = F.softmax(logits, dim=-1)
                next_token = torch.multinomial(probs, 1)
                generated = torch.cat([generated, next_token], dim=1)
        
        return generated


class MotifEngine:
    """
    High-level motif engine with LSTM and Transformer support.
    """
    
    def __init__(self, model_type: str = "lstm", vocab_size: int = 128, device: Optional[str] = None):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.vocab_size = vocab_size
        self.model_type = model_type
        
        if model_type == "transformer":
            self.model = MotifTransformer(vocab_size=vocab_size).to(self.device)
        else:
            self.model = MotifLSTM(vocab_size=vocab_size).to(self.device)
        
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize model weights"""
        for module in self.model.modules():
            if isinstance(module, (nn.Linear, nn.Embedding)):
                nn.init.xavier_uniform_(module.weight)
                if hasattr(module, 'bias') and module.bias is not None:
                    nn.init.zeros_(module.bias)
    
    def load_model(self, model_path: str):
        """Load pretrained model"""
        try:
            self.model.load_state_dict(torch.load(model_path, map_location=self.device))
            self.model.eval()
        except Exception as e:
            print(f"Warning: Could not load motif model: {e}")
    
    def generate(self, seed: List[int], length: int = 32, temperature: float = 1.0) -> List[int]:
        """
        Generate a sequence of token IDs from a seed.
        
        Args:
            seed: Initial sequence of tokens
            length: Desired output length
            temperature: Sampling temperature (higher = more random)
            
        Returns:
            Generated sequence
        """
        if len(seed) == 0:
            seed = [0]  # Default seed
        
        seed_tensor = torch.tensor([seed], dtype=torch.long).to(self.device)
        
        if self.model_type == "transformer":
            generated_tensor = self.model.generate(seed_tensor, length, temperature)
        else:
            generated_tensor = self.model.generate(seed_tensor, length, temperature)
        
        return generated_tensor[0].cpu().tolist()
    
    def fractal_variation(
        self,
        motif: List[int],
        phi: float = 1.61803398875,
        variation_strength: float = 0.3,
    ) -> List[int]:
        """
        Produce a self-similar variation of a motif using fractal/Golden Ratio principles.
        
        Args:
            motif: Original motif
            phi: Golden ratio constant
            variation_strength: How much to vary (0.0-1.0)
            
        Returns:
            Varied motif
        """
        var = []
        step = max(int(round(phi)), 1)
        
        for i, tok in enumerate(motif):
            # Golden ratio-based spacing
            if i % step == 0:
                # Transpose at golden ratio intervals
                variation = int((tok * phi) % self.vocab_size)
                # Blend original and variation
                blended = int(tok * (1 - variation_strength) + variation * variation_strength)
                var.append(blended % self.vocab_size)
            else:
                # Keep original at non-phi positions
                var.append(tok)
        
        return var
    
    def generate_variations(
        self,
        motif: List[int],
        num_variations: int = 5,
        variation_strength: float = 0.3,
    ) -> List[List[int]]:
        """Generate multiple variations of a motif"""
        variations = []
        for i in range(num_variations):
            # Vary the strength based on variation index
            strength = variation_strength * (1.0 + i * 0.1)
            var = self.fractal_variation(motif, variation_strength=strength)
            variations.append(var)
        return variations
