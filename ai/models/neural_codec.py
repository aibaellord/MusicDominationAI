"""
Neural Audio Codec - Optimal Representations
Learn optimal audio representations for compression and faster processing.
"""

from __future__ import annotations

from typing import Optional, Tuple
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F


class Encoder(nn.Module):
    """Encoder for audio compression"""
    
    def __init__(self, input_dim: int = 1, latent_dim: int = 32, channels: int = 64):
        super().__init__()
        self.encoder = nn.Sequential(
            # Downsample
            nn.Conv1d(input_dim, channels, kernel_size=7, stride=2, padding=3),
            nn.ReLU(),
            nn.Conv1d(channels, channels * 2, kernel_size=5, stride=2, padding=2),
            nn.ReLU(),
            nn.Conv1d(channels * 2, channels * 4, kernel_size=3, stride=2, padding=1),
            nn.ReLU(),
            # Bottleneck
            nn.Conv1d(channels * 4, latent_dim, kernel_size=3, padding=1),
        )
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """
        Encode audio to latent representation.
        
        Args:
            x: [batch, channels, length] audio
            
        Returns:
            [batch, latent_dim, length/8] latent representation
        """
        return self.encoder(x)


class Decoder(nn.Module):
    """Decoder for audio reconstruction"""
    
    def __init__(self, latent_dim: int = 32, output_dim: int = 1, channels: int = 64):
        super().__init__()
        self.decoder = nn.Sequential(
            # Upsample
            nn.ConvTranspose1d(latent_dim, channels * 4, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.ConvTranspose1d(channels * 4, channels * 2, kernel_size=3, stride=2, padding=1, output_padding=1),
            nn.ReLU(),
            nn.ConvTranspose1d(channels * 2, channels, kernel_size=5, stride=2, padding=2, output_padding=1),
            nn.ReLU(),
            nn.ConvTranspose1d(channels, output_dim, kernel_size=7, stride=2, padding=3, output_padding=1),
        )
    
    def forward(self, z: torch.Tensor) -> torch.Tensor:
        """
        Decode latent to audio.
        
        Args:
            z: [batch, latent_dim, length] latent representation
            
        Returns:
            [batch, channels, length*8] reconstructed audio
        """
        return self.decoder(z)


class PerceptualLoss(nn.Module):
    """Perceptual loss for audio codec"""
    
    def __init__(self):
        super().__init__()
        # Use a pre-trained feature extractor (simplified)
        self.feature_extractor = nn.Sequential(
            nn.Conv1d(1, 32, kernel_size=7, stride=2, padding=3),
            nn.ReLU(),
            nn.Conv1d(32, 64, kernel_size=5, stride=2, padding=2),
            nn.ReLU(),
        )
    
    def forward(self, x: torch.Tensor, x_recon: torch.Tensor) -> torch.Tensor:
        """
        Compute perceptual loss.
        
        Args:
            x: Original audio
            x_recon: Reconstructed audio
            
        Returns:
            Perceptual loss
        """
        # Extract features
        features_x = self.feature_extractor(x)
        features_recon = self.feature_extractor(x_recon)
        
        # L2 loss in feature space
        loss = F.mse_loss(features_x, features_recon)
        
        return loss


class NeuralCodec(nn.Module):
    """Complete neural audio codec"""
    
    def __init__(
        self,
        input_dim: int = 1,
        latent_dim: int = 32,
        channels: int = 64,
        use_perceptual_loss: bool = True,
    ):
        super().__init__()
        self.encoder = Encoder(input_dim, latent_dim, channels)
        self.decoder = Decoder(latent_dim, input_dim, channels)
        self.use_perceptual_loss = use_perceptual_loss
        
        if use_perceptual_loss:
            self.perceptual_loss = PerceptualLoss()
    
    def encode(self, x: torch.Tensor) -> torch.Tensor:
        """Encode audio to latent"""
        return self.encoder(x)
    
    def decode(self, z: torch.Tensor) -> torch.Tensor:
        """Decode latent to audio"""
        return self.decoder(z)
    
    def forward(self, x: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
        """
        Forward pass: encode and decode.
        
        Args:
            x: [batch, channels, length] audio
            
        Returns:
            (reconstructed_audio, latent)
        """
        z = self.encode(x)
        x_recon = self.decode(z)
        return x_recon, z
    
    def compute_loss(
        self,
        x: torch.Tensor,
        x_recon: torch.Tensor,
        z: torch.Tensor,
        lambda_recon: float = 1.0,
        lambda_perceptual: float = 0.1,
        lambda_latent: float = 0.01,
    ) -> torch.Tensor:
        """
        Compute total loss.
        
        Args:
            x: Original audio
            x_recon: Reconstructed audio
            z: Latent representation
            lambda_recon: Weight for reconstruction loss
            lambda_perceptual: Weight for perceptual loss
            lambda_latent: Weight for latent regularization
            
        Returns:
            Total loss
        """
        # Reconstruction loss
        recon_loss = F.mse_loss(x_recon, x)
        
        # Perceptual loss
        if self.use_perceptual_loss:
            perceptual = self.perceptual_loss(x, x_recon)
        else:
            perceptual = torch.tensor(0.0, device=x.device)
        
        # Latent regularization (encourage compact representation)
        latent_reg = torch.mean(torch.abs(z))
        
        total_loss = (
            lambda_recon * recon_loss +
            lambda_perceptual * perceptual +
            lambda_latent * latent_reg
        )
        
        return total_loss


class NeuralCodecProcessor:
    """High-level interface for neural codec"""
    
    def __init__(
        self,
        model_path: Optional[str] = None,
        device: Optional[str] = None,
        latent_dim: int = 32,
    ):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.model = NeuralCodec(latent_dim=latent_dim).to(self.device)
        
        if model_path:
            self.load_model(model_path)
    
    def load_model(self, path: str):
        """Load pretrained model"""
        try:
            self.model.load_state_dict(torch.load(path, map_location=self.device))
            self.model.eval()
        except Exception as e:
            print(f"Warning: Could not load codec model: {e}")
    
    def compress(self, audio: np.ndarray, sr: int) -> np.ndarray:
        """
        Compress audio to latent representation.
        
        Args:
            audio: Input audio
            sr: Sample rate
            
        Returns:
            Compressed latent representation
        """
        if audio.ndim == 1:
            audio = audio[None, :]
        
        # Convert to tensor
        audio_tensor = torch.from_numpy(audio).float().to(self.device)
        if audio_tensor.ndim == 2:
            audio_tensor = audio_tensor.unsqueeze(1)  # [batch, 1, length]
        
        # Encode
        self.model.eval()
        with torch.no_grad():
            latent = self.model.encode(audio_tensor)
        
        # Convert to numpy
        latent_np = latent.cpu().numpy()
        
        return latent_np
    
    def decompress(self, latent: np.ndarray) -> np.ndarray:
        """
        Decompress latent to audio.
        
        Args:
            latent: Compressed latent representation
            
        Returns:
            Reconstructed audio
        """
        # Convert to tensor
        latent_tensor = torch.from_numpy(latent).float().to(self.device)
        
        # Decode
        self.model.eval()
        with torch.no_grad():
            audio_recon = self.model.decode(latent_tensor)
        
        # Convert to numpy
        audio_np = audio_recon.cpu().numpy()
        if audio_np.shape[1] == 1:
            audio_np = audio_np.squeeze(1)
        
        return audio_np.astype(np.float32)
    
    def process(self, audio: np.ndarray, sr: int) -> np.ndarray:
        """
        Process audio through codec (compress and decompress).
        
        Args:
            audio: Input audio
            sr: Sample rate
            
        Returns:
            Processed audio
        """
        latent = self.compress(audio, sr)
        audio_recon = self.decompress(latent)
        
        # Match length
        if len(audio_recon) < len(audio):
            audio_recon = np.pad(audio_recon, (0, len(audio) - len(audio_recon)))
        else:
            audio_recon = audio_recon[:len(audio)]
        
        return audio_recon.astype(np.float32)

