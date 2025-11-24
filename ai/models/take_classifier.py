"""
Take Classifier Model
CNN-based model for predicting audio quality and SNR
"""

import torch
import torch.nn as nn
import numpy as np
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

class SimpleTakeClassifier(nn.Module):
    """
    Simple CNN-based take classifier.
    
    Input: Mel spectrogram (128 x T)
    Output: Quality score [0, 1] and SNR estimate
    """
    
    def __init__(self, n_mels: int = 128):
        super().__init__()
        
        # Convolutional layers
        self.conv = nn.Sequential(
            # First block
            nn.Conv2d(1, 16, kernel_size=3, padding=1),
            nn.BatchNorm2d(16),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2),
            
            # Second block
            nn.Conv2d(16, 32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(2),
            
            # Third block
            nn.Conv2d(32, 64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(inplace=True),
            nn.AdaptiveAvgPool2d(1)
        )
        
        # Fully connected layers
        self.fc = nn.Sequential(
            nn.Linear(64, 128),
            nn.ReLU(inplace=True),
            nn.Dropout(0.5),
            nn.Linear(128, 64),
            nn.ReLU(inplace=True),
            nn.Dropout(0.3),
            nn.Linear(64, 2)  # [quality_score, snr_estimate]
        )
    
    def forward(self, mel: torch.Tensor) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            mel: Mel spectrogram tensor of shape (B, 1, n_mels, T)
            
        Returns:
            Tensor of shape (B, 2) with [quality_score, snr]
        """
        x = self.conv(mel)
        x = x.view(x.size(0), -1)
        x = self.fc(x)
        return x

class TakeClassifier:
    """
    Wrapper class for TakeClassifier model with loading and prediction methods.
    """
    
    def __init__(self, model: nn.Module = None):
        self.model = model or SimpleTakeClassifier()
        self.model.eval()
    
    @staticmethod
    def load_default() -> 'TakeClassifier':
        """
        Load default (untrained) model.
        In production, this would load a trained checkpoint.
        """
        model = SimpleTakeClassifier()
        return TakeClassifier(model)
    
    @staticmethod
    def load_from_checkpoint(checkpoint_path: str) -> 'TakeClassifier':
        """Load model from checkpoint file"""
        model = SimpleTakeClassifier()
        checkpoint = torch.load(checkpoint_path, map_location='cpu')
        model.load_state_dict(checkpoint['model_state_dict'])
        return TakeClassifier(model)
    
    def predict_quality(self, features: Dict[str, Any]) -> float:
        """
        Predict quality score for audio features.
        
        Args:
            features: Dictionary containing 'mel' key with mel spectrogram
            
        Returns:
            Quality score in range [0, 1]
        """
        mel = features.get("mel")
        if mel is None:
            logger.warning("Mel spectrogram not found in features, returning default quality")
            return 0.5
        
        # Prepare input
        # Convert to log scale and normalize
        mel_log = np.log1p(mel)
        
        # Normalize to [0, 1]
        mel_min = mel_log.min()
        mel_max = mel_log.max()
        if mel_max > mel_min:
            mel_norm = (mel_log - mel_min) / (mel_max - mel_min)
        else:
            mel_norm = mel_log
        
        # Add batch and channel dimensions: (1, 1, n_mels, T)
        mel_tensor = torch.tensor(mel_norm, dtype=torch.float32).unsqueeze(0).unsqueeze(0)
        
        # Predict
        with torch.no_grad():
            output = self.model(mel_tensor)
            quality_raw = output[0, 0].item()
        
        # Apply sigmoid to get [0, 1] range
        quality = torch.sigmoid(torch.tensor(quality_raw)).item()
        
        return quality
    
    def predict_snr(self, features: Dict[str, Any]) -> float:
        """
        Predict SNR estimate for audio features.
        
        Args:
            features: Dictionary containing 'mel' key
            
        Returns:
            SNR estimate in dB
        """
        mel = features.get("mel")
        if mel is None:
            return 20.0  # Default SNR
        
        mel_log = np.log1p(mel)
        mel_min = mel_log.min()
        mel_max = mel_log.max()
        if mel_max > mel_min:
            mel_norm = (mel_log - mel_min) / (mel_max - mel_min)
        else:
            mel_norm = mel_log
        
        mel_tensor = torch.tensor(mel_norm, dtype=torch.float32).unsqueeze(0).unsqueeze(0)
        
        with torch.no_grad():
            output = self.model(mel_tensor)
            snr_raw = output[0, 1].item()
        
        # Map to reasonable SNR range [0, 60] dB
        snr = 30.0 + 30.0 * torch.tanh(torch.tensor(snr_raw)).item()
        
        return snr

    # Export utilities
    def to_torchscript(self, example_input: torch.Tensor) -> torch.jit.ScriptModule:
        """
        Create a TorchScript version suitable for runtime deployment.
        """
        self.model.eval()
        with torch.no_grad():
            scripted = torch.jit.trace(self.model, example_input)
        return scripted

    def export_onnx(self, onnx_path: str, example_input: torch.Tensor) -> str:
        """
        Export ONNX model for interoperability (e.g., ONNX Runtime).
        """
        self.model.eval()
        torch.onnx.export(
            self.model,
            example_input,
            onnx_path,
            input_names=["mel"],
            output_names=["quality_snr"],
            dynamic_axes={"mel": {0: "batch", 3: "time"}, "quality_snr": {0: "batch"}},
            opset_version=13,
        )
        logger.info(f"Exported TakeClassifier ONNX to {onnx_path}")
        return onnx_path

    def quantize_dynamic(self) -> 'TakeClassifier':
        """
        Dynamic quantization (Linear layers) for faster CPU inference.
        """
        try:
            import torch.quantization as tq
            qmodel = SimpleTakeClassifier()
            qmodel.load_state_dict(self.model.state_dict())
            qmodel = tq.quantize_dynamic(qmodel, {torch.nn.Linear}, dtype=torch.qint8)
            qc = TakeClassifier(qmodel)
            logger.info("Applied dynamic quantization to TakeClassifier")
            return qc
        except Exception as e:
            logger.warning(f"Quantization failed, returning original model: {e}")
            return self

