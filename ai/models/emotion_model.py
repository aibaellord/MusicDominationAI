"""
Emotion Model
CNN + Transformer model for predicting emotional content of audio
"""

import torch
import torch.nn as nn
import numpy as np
from typing import Dict, Any, List
import logging

logger = logging.getLogger(__name__)

class EmotionNet(nn.Module):
    """
    Emotion prediction network using GRU + Transformer.
    
    Input: MFCC features (13 x T)
    Output: Emotion vector [valence, arousal, tension, clarity] each in [0, 1]
    """
    
    def __init__(self, n_mfcc: int = 13, hidden_size: int = 128):
        super().__init__()
        
        # Bidirectional GRU for temporal modeling
        self.rnn = nn.GRU(
            input_size=n_mfcc,
            hidden_size=hidden_size,
            num_layers=2,
            batch_first=True,
            bidirectional=True,
            dropout=0.3
        )
        
        # Attention mechanism
        self.attention = nn.MultiheadAttention(
            embed_dim=hidden_size * 2,
            num_heads=8,
            dropout=0.1,
            batch_first=True
        )
        
        # Fully connected layers
        self.fc = nn.Sequential(
            nn.Linear(hidden_size * 2, 256),
            nn.ReLU(inplace=True),
            nn.Dropout(0.4),
            nn.Linear(256, 128),
            nn.ReLU(inplace=True),
            nn.Dropout(0.3),
            nn.Linear(128, 64),
            nn.ReLU(inplace=True),
            nn.Dropout(0.2),
            nn.Linear(64, 4)  # [valence, arousal, tension, clarity]
        )
    
    def forward(self, mfcc: torch.Tensor) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            mfcc: MFCC tensor of shape (B, n_mfcc, T) or (B, T, n_mfcc)
            
        Returns:
            Emotion vector of shape (B, 4)
        """
        # Ensure shape is (B, T, n_mfcc)
        if mfcc.dim() == 3 and mfcc.size(1) != mfcc.size(-1):
            mfcc = mfcc.transpose(1, 2)
        
        # RNN encoding
        rnn_out, _ = self.rnn(mfcc)
        
        # Self-attention
        attn_out, _ = self.attention(rnn_out, rnn_out, rnn_out)
        
        # Global average pooling
        pooled = attn_out.mean(dim=1)
        
        # Final prediction
        emotion = self.fc(pooled)
        
        return emotion

class EmotionModel:
    """
    Wrapper class for EmotionModel with loading and prediction methods.
    """
    
    def __init__(self, model: nn.Module = None):
        self.model = model or EmotionNet()
        self.model.eval()
    
    @staticmethod
    def load_default() -> 'EmotionModel':
        """Load default (untrained) model"""
        model = EmotionNet()
        return EmotionModel(model)
    
    @staticmethod
    def load_from_checkpoint(checkpoint_path: str) -> 'EmotionModel':
        """Load model from checkpoint file"""
        model = EmotionNet()
        checkpoint = torch.load(checkpoint_path, map_location='cpu')
        model.load_state_dict(checkpoint['model_state_dict'])
        return EmotionModel(model)
    
    def predict_emotion(self, features: Dict[str, Any]) -> np.ndarray:
        """
        Predict emotion vector for audio features.
        
        Args:
            features: Dictionary containing 'mfcc' key with MFCC features
            
        Returns:
            NumPy array of shape (4,) with [valence, arousal, tension, clarity]
            Each value in range [0, 1]
        """
        mfcc = features.get("mfcc")
        if mfcc is None:
            logger.warning("MFCC not found in features, returning default emotion")
            return np.array([0.5, 0.5, 0.5, 0.5])
        
        # Prepare input: (1, n_mfcc, T)
        mfcc_tensor = torch.tensor(mfcc, dtype=torch.float32).unsqueeze(0)
        
        # Predict
        with torch.no_grad():
            output = self.model(mfcc_tensor)
            emotion_raw = output[0].numpy()
        
        # Apply sigmoid to get [0, 1] range
        emotion = 1.0 / (1.0 + np.exp(-emotion_raw))
        
        return emotion
    
    def predict_emotion_batch(self, features_list: List[Dict[str, Any]]) -> np.ndarray:
        """
        Predict emotion for a batch of features.
        
        Args:
            features_list: List of feature dictionaries
            
        Returns:
            NumPy array of shape (N, 4)
        """
        mfcc_list = []
        for features in features_list:
            mfcc = features.get("mfcc")
            if mfcc is None:
                mfcc = np.zeros((13, 100))  # Default shape
            mfcc_list.append(mfcc)
        
        # Stack into batch: (B, n_mfcc, T)
        max_t = max(mfcc.shape[1] for mfcc in mfcc_list)
        mfcc_batch = []
        for mfcc in mfcc_list:
            if mfcc.shape[1] < max_t:
                # Pad with zeros
                pad_width = ((0, 0), (0, max_t - mfcc.shape[1]))
                mfcc = np.pad(mfcc, pad_width, mode='constant')
            mfcc_batch.append(mfcc)
        
        mfcc_tensor = torch.tensor(np.stack(mfcc_batch), dtype=torch.float32)
        
        with torch.no_grad():
            output = self.model(mfcc_tensor)
            emotion_raw = output.numpy()
        
        emotion = 1.0 / (1.0 + np.exp(-emotion_raw))
        
        return emotion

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
            input_names=["mfcc"],
            output_names=["emotion"],
            dynamic_axes={"mfcc": {0: "batch", 2: "time"}, "emotion": {0: "batch"}},
            opset_version=13,
        )
        logger.info(f"Exported EmotionModel ONNX to {onnx_path}")
        return onnx_path

    def quantize_dynamic(self) -> 'EmotionModel':
        """
        Dynamic quantization (Linear layers) for faster CPU inference.
        """
        try:
            import torch.quantization as tq
            qmodel = EmotionNet()
            qmodel.load_state_dict(self.model.state_dict())
            qmodel = tq.quantize_dynamic(qmodel, {torch.nn.Linear}, dtype=torch.qint8)
            qm = EmotionModel(qmodel)
            logger.info("Applied dynamic quantization to EmotionModel")
            return qm
        except Exception as e:
            logger.warning(f"Quantization failed, returning original model: {e}")
            return self

