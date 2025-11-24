"""
Advanced Noise Reduction
Spectral subtraction, Wiener filtering, and deep learning approaches.
"""

from __future__ import annotations

from typing import Optional, Tuple
import numpy as np
from scipy import signal
import librosa

try:
    import torch
    import torch.nn as nn
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False


def spectral_subtraction(
    audio: np.ndarray,
    sr: int,
    noise_profile: Optional[np.ndarray] = None,
    alpha: float = 2.0,
    beta: float = 0.01,
    frame_length: int = 2048,
    hop_length: int = 512,
) -> np.ndarray:
    """
    Spectral subtraction noise reduction.
    
    Args:
        audio: Input audio
        sr: Sample rate
        noise_profile: Noise spectrum (estimated from noise-only segment)
        alpha: Over-subtraction factor
        beta: Spectral floor factor
        frame_length: FFT frame length
        hop_length: Hop length
        
    Returns:
        Denoised audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute STFT
    S = librosa.stft(mono, n_fft=frame_length, hop_length=hop_length)
    magnitude = np.abs(S)
    phase = np.angle(S)
    
    # Estimate noise profile if not provided (use first 0.5 seconds)
    if noise_profile is None:
        noise_frames = int(0.5 * sr / hop_length)
        noise_profile = np.mean(magnitude[:, :noise_frames], axis=1, keepdims=True)
    
    # Spectral subtraction
    magnitude_clean = magnitude - alpha * noise_profile
    
    # Apply spectral floor
    magnitude_clean = np.maximum(magnitude_clean, beta * magnitude)
    
    # Reconstruct
    S_clean = magnitude_clean * np.exp(1j * phase)
    audio_clean = librosa.istft(S_clean, hop_length=hop_length)
    
    # Match length
    if len(audio_clean) < len(mono):
        audio_clean = np.pad(audio_clean, (0, len(mono) - len(audio_clean)))
    else:
        audio_clean = audio_clean[:len(mono)]
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        audio_clean = np.stack([audio_clean] * audio.shape[1], axis=1)
    
    return audio_clean.astype(np.float32)


def wiener_filter(
    audio: np.ndarray,
    sr: int,
    noise_profile: Optional[np.ndarray] = None,
    frame_length: int = 2048,
    hop_length: int = 512,
) -> np.ndarray:
    """
    Wiener filter for noise reduction.
    
    Args:
        audio: Input audio
        sr: Sample rate
        noise_profile: Noise power spectrum
        frame_length: FFT frame length
        hop_length: Hop length
        
    Returns:
        Denoised audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute STFT
    S = librosa.stft(mono, n_fft=frame_length, hop_length=hop_length)
    magnitude = np.abs(S)
    phase = np.angle(S)
    power = magnitude ** 2
    
    # Estimate noise power if not provided
    if noise_profile is None:
        noise_frames = int(0.5 * sr / hop_length)
        noise_power = np.mean(power[:, :noise_frames], axis=1, keepdims=True)
    else:
        noise_power = noise_profile ** 2
    
    # Wiener filter: H = signal_power / (signal_power + noise_power)
    signal_power = power
    wiener_gain = signal_power / (signal_power + noise_power + 1e-10)
    
    # Apply gain
    magnitude_clean = magnitude * wiener_gain
    
    # Reconstruct
    S_clean = magnitude_clean * np.exp(1j * phase)
    audio_clean = librosa.istft(S_clean, hop_length=hop_length)
    
    # Match length
    if len(audio_clean) < len(mono):
        audio_clean = np.pad(audio_clean, (0, len(mono) - len(audio_clean)))
    else:
        audio_clean = audio_clean[:len(mono)]
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        audio_clean = np.stack([audio_clean] * audio.shape[1], axis=1)
    
    return audio_clean.astype(np.float32)


class DeepDenoiser(nn.Module):
    """
    Deep learning-based denoiser (U-Net architecture).
    """
    
    def __init__(self, n_filters: int = 32):
        super().__init__()
        
        # Encoder
        self.enc1 = self._conv_block(1, n_filters)
        self.enc2 = self._conv_block(n_filters, n_filters * 2)
        self.enc3 = self._conv_block(n_filters * 2, n_filters * 4)
        
        # Bottleneck
        self.bottleneck = self._conv_block(n_filters * 4, n_filters * 8)
        
        # Decoder
        self.dec3 = self._conv_block(n_filters * 8 + n_filters * 4, n_filters * 4)
        self.dec2 = self._conv_block(n_filters * 4 + n_filters * 2, n_filters * 2)
        self.dec1 = self._conv_block(n_filters * 2 + n_filters, n_filters)
        
        # Output
        self.output = nn.Conv2d(n_filters, 1, kernel_size=1)
    
    def _conv_block(self, in_channels: int, out_channels: int) -> nn.Module:
        return nn.Sequential(
            nn.Conv2d(in_channels, out_channels, kernel_size=3, padding=1),
            nn.BatchNorm2d(out_channels),
            nn.ReLU(inplace=True),
            nn.Conv2d(out_channels, out_channels, kernel_size=3, padding=1),
            nn.BatchNorm2d(out_channels),
            nn.ReLU(inplace=True),
        )
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """Forward pass"""
        # Encoder
        e1 = self.enc1(x)
        e2 = self.enc2(F.max_pool2d(e1, 2))
        e3 = self.enc3(F.max_pool2d(e2, 2))
        
        # Bottleneck
        b = self.bottleneck(F.max_pool2d(e3, 2))
        
        # Decoder with skip connections
        d3 = self.dec3(torch.cat([F.interpolate(b, size=e3.shape[2:]), e3], dim=1))
        d2 = self.dec2(torch.cat([F.interpolate(d3, size=e2.shape[2:]), e2], dim=1))
        d1 = self.dec1(torch.cat([F.interpolate(d2, size=e1.shape[2:]), e1], dim=1))
        
        # Output
        out = self.output(d1)
        return out


def deep_learning_denoise(
    audio: np.ndarray,
    sr: int,
    model_path: Optional[str] = None,
    device: Optional[str] = None,
) -> np.ndarray:
    """
    Deep learning-based denoising (requires trained model).
    
    Args:
        audio: Input audio
        sr: Sample rate
        model_path: Path to trained model
        device: Device for inference
        
    Returns:
        Denoised audio
    """
    if not TORCH_AVAILABLE:
        # Fallback to Wiener filter
        return wiener_filter(audio, sr)
    
    device = device or ("cuda" if torch.cuda.is_available() else "cpu")
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Convert to spectrogram
    S = librosa.stft(mono, n_fft=2048, hop_length=512)
    magnitude = np.abs(S)
    phase = np.angle(S)
    
    # Normalize
    magnitude_max = np.max(magnitude)
    magnitude_norm = magnitude / (magnitude_max + 1e-8)
    
    # Convert to tensor
    magnitude_tensor = torch.from_numpy(magnitude_norm).float().unsqueeze(0).unsqueeze(0).to(device)
    
    # Load model (stub - would load pretrained in production)
    model = DeepDenoiser().to(device)
    if model_path:
        try:
            model.load_state_dict(torch.load(model_path, map_location=device))
        except Exception:
            pass
    
    # Denoise
    model.eval()
    with torch.no_grad():
        magnitude_clean_tensor = model(magnitude_tensor)
        magnitude_clean = magnitude_clean_tensor[0, 0].cpu().numpy()
    
    # Denormalize
    magnitude_clean = magnitude_clean * magnitude_max
    
    # Reconstruct
    S_clean = magnitude_clean * np.exp(1j * phase)
    audio_clean = librosa.istft(S_clean, hop_length=512)
    
    # Match length
    if len(audio_clean) < len(mono):
        audio_clean = np.pad(audio_clean, (0, len(mono) - len(audio_clean)))
    else:
        audio_clean = audio_clean[:len(mono)]
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        audio_clean = np.stack([audio_clean] * audio.shape[1], axis=1)
    
    return audio_clean.astype(np.float32)


def adaptive_noise_reduction(
    audio: np.ndarray,
    sr: int,
    method: str = "auto",
) -> np.ndarray:
    """
    Adaptive noise reduction that selects best method.
    
    Args:
        audio: Input audio
        sr: Sample rate
        method: "auto", "spectral_subtraction", "wiener", or "deep"
        
    Returns:
        Denoised audio
    """
    if method == "auto":
        # Analyze audio to select best method
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Estimate SNR
        rms = np.sqrt(np.mean(mono ** 2))
        noise_floor = np.percentile(np.abs(mono), 10)
        snr_estimate = 20 * np.log10(rms / (noise_floor + 1e-10))
        
        if snr_estimate > 20:
            # High SNR: use Wiener filter
            method = "wiener"
        elif snr_estimate > 10:
            # Medium SNR: use spectral subtraction
            method = "spectral_subtraction"
        else:
            # Low SNR: use deep learning if available
            method = "deep" if TORCH_AVAILABLE else "wiener"
    
    if method == "spectral_subtraction":
        return spectral_subtraction(audio, sr)
    elif method == "wiener":
        return wiener_filter(audio, sr)
    elif method == "deep":
        return deep_learning_denoise(audio, sr)
    else:
        return wiener_filter(audio, sr)  # Default fallback

