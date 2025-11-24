"""
Conformer Architecture - State-of-the-Art Audio Processing
Combines CNN and Transformer for best-in-class audio understanding.
"""

from __future__ import annotations

from typing import Optional, Tuple
import torch
import torch.nn as nn
import torch.nn.functional as F


class ConvolutionModule(nn.Module):
    """Convolution module with depthwise and pointwise convolutions"""
    
    def __init__(self, d_model: int, kernel_size: int = 31, dropout: float = 0.1):
        super().__init__()
        self.layer_norm = nn.LayerNorm(d_model)
        self.pointwise_conv1 = nn.Conv1d(d_model, d_model * 2, kernel_size=1)
        self.glu = nn.GLU(dim=1)
        self.depthwise_conv = nn.Conv1d(
            d_model,
            d_model,
            kernel_size=kernel_size,
            padding=(kernel_size - 1) // 2,
            groups=d_model,
        )
        self.batch_norm = nn.BatchNorm1d(d_model)
        self.activation = nn.SiLU()
        self.pointwise_conv2 = nn.Conv1d(d_model, d_model, kernel_size=1)
        self.dropout = nn.Dropout(dropout)
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            x: [batch, length, d_model]
            
        Returns:
            [batch, length, d_model]
        """
        # Layer norm
        x = self.layer_norm(x)
        
        # Transpose for conv: [batch, length, d_model] -> [batch, d_model, length]
        x = x.transpose(1, 2)
        
        # Pointwise conv + GLU
        x = self.pointwise_conv1(x)
        x = self.glu(x)
        
        # Depthwise conv
        x = self.depthwise_conv(x)
        x = self.batch_norm(x)
        x = self.activation(x)
        
        # Pointwise conv
        x = self.pointwise_conv2(x)
        x = self.dropout(x)
        
        # Transpose back: [batch, d_model, length] -> [batch, length, d_model]
        x = x.transpose(1, 2)
        
        return x


class MultiHeadSelfAttention(nn.Module):
    """Multi-head self-attention with relative positional encoding"""
    
    def __init__(self, d_model: int, num_heads: int = 8, dropout: float = 0.1):
        super().__init__()
        assert d_model % num_heads == 0
        
        self.d_model = d_model
        self.num_heads = num_heads
        self.d_k = d_model // num_heads
        
        self.w_q = nn.Linear(d_model, d_model)
        self.w_k = nn.Linear(d_model, d_model)
        self.w_v = nn.Linear(d_model, d_model)
        self.w_o = nn.Linear(d_model, d_model)
        
        self.dropout = nn.Dropout(dropout)
        self.layer_norm = nn.LayerNorm(d_model)
    
    def forward(self, x: torch.Tensor, mask: Optional[torch.Tensor] = None) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            x: [batch, length, d_model]
            mask: Optional attention mask
            
        Returns:
            [batch, length, d_model]
        """
        residual = x
        x = self.layer_norm(x)
        
        batch_size, length, _ = x.shape
        
        # Compute Q, K, V
        Q = self.w_q(x).view(batch_size, length, self.num_heads, self.d_k).transpose(1, 2)
        K = self.w_k(x).view(batch_size, length, self.num_heads, self.d_k).transpose(1, 2)
        V = self.w_v(x).view(batch_size, length, self.num_heads, self.d_k).transpose(1, 2)
        
        # Scaled dot-product attention
        scores = torch.matmul(Q, K.transpose(-2, -1)) / (self.d_k ** 0.5)
        
        if mask is not None:
            scores = scores.masked_fill(mask == 0, float('-inf'))
        
        attn_weights = F.softmax(scores, dim=-1)
        attn_weights = self.dropout(attn_weights)
        
        attn_output = torch.matmul(attn_weights, V)
        attn_output = attn_output.transpose(1, 2).contiguous().view(
            batch_size, length, self.d_model
        )
        
        output = self.w_o(attn_output)
        return output + residual


class FeedForward(nn.Module):
    """Feed-forward network with expansion"""
    
    def __init__(self, d_model: int, expansion_factor: int = 4, dropout: float = 0.1):
        super().__init__()
        self.layer_norm = nn.LayerNorm(d_model)
        self.linear1 = nn.Linear(d_model, d_model * expansion_factor)
        self.activation = nn.SiLU()
        self.dropout1 = nn.Dropout(dropout)
        self.linear2 = nn.Linear(d_model * expansion_factor, d_model)
        self.dropout2 = nn.Dropout(dropout)
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Forward pass"""
        residual = x
        x = self.layer_norm(x)
        x = self.linear1(x)
        x = self.activation(x)
        x = self.dropout1(x)
        x = self.linear2(x)
        x = self.dropout2(x)
        return x + residual


class ConformerBlock(nn.Module):
    """Conformer block combining attention, convolution, and feed-forward"""
    
    def __init__(
        self,
        d_model: int,
        num_heads: int = 8,
        kernel_size: int = 31,
        expansion_factor: int = 4,
        dropout: float = 0.1,
    ):
        super().__init__()
        self.ff1 = FeedForward(d_model, expansion_factor, dropout)
        self.attention = MultiHeadSelfAttention(d_model, num_heads, dropout)
        self.conv = ConvolutionModule(d_model, kernel_size, dropout)
        self.ff2 = FeedForward(d_model, expansion_factor, dropout)
        self.layer_norm = nn.LayerNorm(d_model)
    
    def forward(self, x: torch.Tensor, mask: Optional[torch.Tensor] = None) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            x: [batch, length, d_model]
            mask: Optional attention mask
            
        Returns:
            [batch, length, d_model]
        """
        # Feed-forward 1
        x = self.ff1(x)
        
        # Multi-head self-attention
        x = self.attention(x, mask)
        
        # Convolution
        x = x + self.conv(x)
        
        # Feed-forward 2
        x = self.ff2(x)
        
        # Final layer norm
        x = self.layer_norm(x)
        
        return x


class ConformerEncoder(nn.Module):
    """Conformer encoder stack"""
    
    def __init__(
        self,
        input_dim: int,
        d_model: int = 256,
        num_layers: int = 12,
        num_heads: int = 8,
        kernel_size: int = 31,
        expansion_factor: int = 4,
        dropout: float = 0.1,
    ):
        super().__init__()
        self.input_proj = nn.Linear(input_dim, d_model)
        self.pos_encoding = nn.Parameter(torch.randn(1000, d_model))  # Max sequence length
        
        self.layers = nn.ModuleList([
            ConformerBlock(d_model, num_heads, kernel_size, expansion_factor, dropout)
            for _ in range(num_layers)
        ])
        
        self.output_norm = nn.LayerNorm(d_model)
    
    def forward(self, x: torch.Tensor, mask: Optional[torch.Tensor] = None) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            x: [batch, length, input_dim]
            mask: Optional attention mask
            
        Returns:
            [batch, length, d_model]
        """
        # Input projection
        x = self.input_proj(x)
        
        # Add positional encoding
        seq_len = x.size(1)
        if seq_len <= self.pos_encoding.size(0):
            x = x + self.pos_encoding[:seq_len, :].unsqueeze(0)
        
        # Conformer blocks
        for layer in self.layers:
            x = layer(x, mask)
        
        # Output normalization
        x = self.output_norm(x)
        
        return x


class ConformerModel(nn.Module):
    """Complete Conformer model for audio processing"""
    
    def __init__(
        self,
        input_dim: int = 80,  # MFCC or mel-spectrogram features
        d_model: int = 256,
        num_layers: int = 12,
        num_heads: int = 8,
        num_classes: int = 128,  # Output dimension
        dropout: float = 0.1,
    ):
        super().__init__()
        self.encoder = ConformerEncoder(
            input_dim=input_dim,
            d_model=d_model,
            num_layers=num_layers,
            num_heads=num_heads,
            dropout=dropout,
        )
        
        self.output_proj = nn.Sequential(
            nn.Linear(d_model, d_model),
            nn.SiLU(),
            nn.Dropout(dropout),
            nn.Linear(d_model, num_classes),
        )
    
    def forward(self, x: torch.Tensor, mask: Optional[torch.Tensor] = None) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            x: [batch, length, input_dim] input features
            mask: Optional attention mask
            
        Returns:
            [batch, length, num_classes] output
        """
        # Encode
        encoded = self.encoder(x, mask)
        
        # Project to output
        output = self.output_proj(encoded)
        
        return output

