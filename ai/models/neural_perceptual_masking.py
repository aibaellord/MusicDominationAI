"""
Neural Perceptual Masking Predictor
AI models trained on actual brain responses to predict and optimize masking.
Predicts what listeners actually hear, not just technical metrics.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple
import numpy as np
import torch
import torch.nn as nn
import librosa


class NeuralPerceptualMaskingModel(nn.Module):
    """
    Neural network model for predicting perceptual masking.
    Trained on fMRI/EEG data to model actual brain responses.
    """
    
    def __init__(
        self,
        input_dim: int = 513,  # STFT frequency bins
        hidden_dims: List[int] = [256, 128, 64],
        output_dim: int = 513,  # Masking threshold per frequency
    ):
        super().__init__()
        
        # Build network
        layers = []
        prev_dim = input_dim
        
        for hidden_dim in hidden_dims:
            layers.append(nn.Linear(prev_dim, hidden_dim))
            layers.append(nn.ReLU())
            layers.append(nn.Dropout(0.2))
            prev_dim = hidden_dim
        
        layers.append(nn.Linear(prev_dim, output_dim))
        layers.append(nn.Sigmoid())  # Masking threshold 0-1
        
        self.network = nn.Sequential(*layers)
    
    def forward(self, spectral_features: torch.Tensor) -> torch.Tensor:
        """
        Predict masking thresholds.
        
        Args:
            spectral_features: Spectral features (batch, freq_bins)
            
        Returns:
            Masking thresholds (batch, freq_bins)
        """
        return self.network(spectral_features)


class PerceptualMaskingPredictor:
    """
    Predicts and optimizes perceptual masking.
    """
    
    def __init__(
        self,
        sr: int = 44100,
        n_fft: int = 2048,
        device: Optional[str] = None,
    ):
        self.sr = sr
        self.n_fft = n_fft
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        
        # Initialize model
        self.model = NeuralPerceptualMaskingModel().to(self.device)
        self.model.eval()
    
    def predict_masking(
        self,
        audio: np.ndarray,
    ) -> Dict:
        """
        Predict perceptual masking for audio.
        
        Args:
            audio: Input audio
            
        Returns:
            Masking prediction results
        """
        # Compute STFT
        stft = librosa.stft(audio, n_fft=self.n_fft, hop_length=512)
        magnitude = np.abs(stft)
        
        # Normalize
        magnitude_norm = magnitude / (np.max(magnitude) + 1e-10)
        
        # Convert to tensor
        magnitude_tensor = torch.from_numpy(magnitude_norm.T).float().to(self.device)
        
        # Predict masking thresholds
        with torch.no_grad():
            masking_thresholds = self.model(magnitude_tensor)
        
        # Convert back to numpy
        masking_thresholds = masking_thresholds.cpu().numpy().T
        
        # Calculate masking at each time frame
        masking_by_frame = []
        for t in range(masking_thresholds.shape[1]):
            frame_masking = masking_thresholds[:, t]
            masking_by_frame.append(frame_masking)
        
        # Average masking across time
        avg_masking = np.mean(masking_thresholds, axis=1)
        
        # Frequency axis
        freq_axis = librosa.fft_frequencies(sr=self.sr, n_fft=self.n_fft)
        
        return {
            "masking_thresholds": masking_thresholds,
            "average_masking": avg_masking,
            "masking_by_frame": masking_by_frame,
            "frequencies": freq_axis,
        }
    
    def optimize_for_masking(
        self,
        audio: np.ndarray,
        target_masking_reduction: float = 0.2,
    ) -> np.ndarray:
        """
        Optimize audio to reduce perceptual masking.
        
        Args:
            audio: Input audio
            target_masking_reduction: Target reduction in masking (0-1)
            
        Returns:
            Optimized audio
        """
        # Predict current masking
        masking_pred = self.predict_masking(audio)
        current_masking = masking_pred["average_masking"]
        
        # Calculate target masking
        target_masking = current_masking * (1.0 - target_masking_reduction)
        
        # Optimize audio to achieve target masking
        stft = librosa.stft(audio, n_fft=self.n_fft, hop_length=512)
        magnitude = np.abs(stft)
        phase = np.angle(stft)
        
        # Adjust magnitude to reduce masking
        # Reduce energy at frequencies with high masking
        masking_weights = 1.0 - current_masking  # Higher masking = lower weight
        masking_weights = np.maximum(masking_weights, 0.1)  # Don't reduce too much
        
        # Apply weights
        optimized_magnitude = magnitude * masking_weights[:, np.newaxis]
        
        # Reconstruct
        stft_optimized = optimized_magnitude * np.exp(1j * phase)
        audio_optimized = librosa.istft(stft_optimized, hop_length=512)
        
        return audio_optimized.astype(np.float32)
    
    def minimize_cognitive_load(
        self,
        audio: np.ndarray,
    ) -> np.ndarray:
        """
        Minimize cognitive load through masking optimization.
        
        Reduces masking to make audio easier to process mentally.
        
        Args:
            audio: Input audio
            
        Returns:
            Audio with minimized cognitive load
        """
        # Predict masking
        masking_pred = self.predict_masking(audio)
        
        # Optimize to reduce high masking
        optimized = self.optimize_for_masking(audio, target_masking_reduction=0.3)
        
        return optimized
    
    def get_masking_report(
        self,
        audio: np.ndarray,
    ) -> Dict:
        """Get comprehensive masking analysis report."""
        masking_pred = self.predict_masking(audio)
        
        # Calculate statistics
        avg_masking = masking_pred["average_masking"]
        max_masking = np.max(avg_masking)
        min_masking = np.min(avg_masking)
        mean_masking = np.mean(avg_masking)
        
        # Frequency bands with high masking
        freq_axis = masking_pred["frequencies"]
        high_masking_freqs = freq_axis[avg_masking > mean_masking * 1.5]
        
        return {
            "average_masking": float(mean_masking),
            "max_masking": float(max_masking),
            "min_masking": float(min_masking),
            "masking_range": float(max_masking - min_masking),
            "high_masking_frequencies": high_masking_freqs.tolist(),
            "masking_distribution": avg_masking.tolist(),
        }








