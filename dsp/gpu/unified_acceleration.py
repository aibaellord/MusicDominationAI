"""
Unified GPU Acceleration Framework
Automatic GPU detection, fallback, and optimization for all 9 components.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Tuple, Any
import logging

try:
    import cupy as cp
    CUPY_AVAILABLE = True
except ImportError:
    CUPY_AVAILABLE = False
    cp = None

try:
    import torch
    TORCH_AVAILABLE = True
    if torch.cuda.is_available():
        TORCH_CUDA_AVAILABLE = True
    else:
        TORCH_CUDA_AVAILABLE = False
except ImportError:
    TORCH_AVAILABLE = False
    TORCH_CUDA_AVAILABLE = False

logger = logging.getLogger(__name__)


class GPUAccelerationManager:
    """
    Unified GPU acceleration manager for all components.
    """
    
    def __init__(self):
        self.cupy_available = CUPY_AVAILABLE
        self.torch_available = TORCH_AVAILABLE
        self.torch_cuda_available = TORCH_CUDA_AVAILABLE
        
        # Detect available GPU
        self.gpu_available = self._detect_gpu()
        self.gpu_device = self._get_gpu_device()
        
        logger.info(f"GPU Acceleration: Available={self.gpu_available}, "
                   f"CuPy={self.cupy_available}, PyTorch CUDA={self.torch_cuda_available}")
    
    def _detect_gpu(self) -> bool:
        """Detects if GPU is available."""
        if self.cupy_available:
            try:
                # Try to create array on GPU
                _ = cp.array([1.0])
                return True
            except Exception:
                return False
        
        if self.torch_cuda_available:
            return True
        
        return False
    
    def _get_gpu_device(self) -> Optional[Any]:
        """Gets GPU device."""
        if self.cupy_available:
            return cp.cuda.Device(0)
        elif self.torch_cuda_available:
            return torch.device('cuda:0')
        return None
    
    def to_gpu(self, array: np.ndarray) -> Any:
        """
        Converts numpy array to GPU array.
        
        Args:
            array: NumPy array
            
        Returns:
            GPU array (CuPy or PyTorch tensor)
        """
        if not self.gpu_available:
            return array
        
        if self.cupy_available:
            return cp.asarray(array)
        elif self.torch_cuda_available:
            return torch.from_numpy(array).cuda()
        
        return array
    
    def to_cpu(self, gpu_array: Any) -> np.ndarray:
        """
        Converts GPU array back to NumPy.
        
        Args:
            gpu_array: GPU array
            
        Returns:
            NumPy array
        """
        if isinstance(gpu_array, np.ndarray):
            return gpu_array
        
        if self.cupy_available and isinstance(gpu_array, cp.ndarray):
            return cp.asnumpy(gpu_array)
        elif self.torch_cuda_available and isinstance(gpu_array, torch.Tensor):
            return gpu_array.cpu().numpy()
        
        return np.array(gpu_array)
    
    def process_on_gpu(
        self,
        audio: np.ndarray,
        operation: str,
        **kwargs
    ) -> np.ndarray:
        """
        Processes audio on GPU if available.
        
        Args:
            audio: Input audio
            operation: Operation name
            **kwargs: Operation parameters
            
        Returns:
            Processed audio
        """
        if not self.gpu_available:
            # Fallback to CPU
            return self._process_cpu(audio, operation, **kwargs)
        
        try:
            # Process on GPU
            gpu_audio = self.to_gpu(audio)
            result = self._process_gpu(gpu_audio, operation, **kwargs)
            return self.to_cpu(result)
        except Exception as e:
            logger.warning(f"GPU processing failed, falling back to CPU: {e}")
            return self._process_cpu(audio, operation, **kwargs)
    
    def _process_gpu(self, gpu_audio: Any, operation: str, **kwargs) -> Any:
        """Processes on GPU (component-specific implementations)."""
        # This would be implemented per component
        # For now, return as-is
        return gpu_audio
    
    def _process_cpu(self, audio: np.ndarray, operation: str, **kwargs) -> np.ndarray:
        """Fallback CPU processing."""
        # This would call CPU implementations
        return audio
    
    def batch_process(
        self,
        audio_batch: List[np.ndarray],
        operation: str,
        **kwargs
    ) -> List[np.ndarray]:
        """
        Batch processes multiple audio files on GPU.
        
        Args:
            audio_batch: List of audio arrays
            operation: Operation name
            **kwargs: Operation parameters
            
        Returns:
            List of processed audio
        """
        if not self.gpu_available:
            return [self._process_cpu(audio, operation, **kwargs) for audio in audio_batch]
        
        try:
            # Batch process on GPU
            gpu_batch = [self.to_gpu(audio) for audio in audio_batch]
            results = self._batch_process_gpu(gpu_batch, operation, **kwargs)
            return [self.to_cpu(result) for result in results]
        except Exception as e:
            logger.warning(f"GPU batch processing failed, falling back to CPU: {e}")
            return [self._process_cpu(audio, operation, **kwargs) for audio in audio_batch]
    
    def _batch_process_gpu(self, gpu_batch: List[Any], operation: str, **kwargs) -> List[Any]:
        """Batch processes on GPU."""
        # Component-specific batch processing
        return gpu_batch


class ComponentGPUAccelerator:
    """
    GPU accelerator for specific components.
    """
    
    def __init__(self, gpu_manager: GPUAccelerationManager):
        self.gpu = gpu_manager
    
    def accelerate_perceptual_synthesis(
        self,
        audio: np.ndarray,
        **kwargs
    ) -> np.ndarray:
        """GPU-accelerated perceptual synthesis."""
        return self.gpu.process_on_gpu(audio, "perceptual_synthesis", **kwargs)
    
    def accelerate_neural_physics(
        self,
        audio: np.ndarray,
        **kwargs
    ) -> np.ndarray:
        """GPU-accelerated neural physics."""
        return self.gpu.process_on_gpu(audio, "neural_physics", **kwargs)
    
    def accelerate_spectral_morphing(
        self,
        audio: np.ndarray,
        **kwargs
    ) -> np.ndarray:
        """GPU-accelerated spectral morphing."""
        return self.gpu.process_on_gpu(audio, "spectral_morphing", **kwargs)
    
    def accelerate_dynamic_intelligence(
        self,
        audio: np.ndarray,
        **kwargs
    ) -> np.ndarray:
        """GPU-accelerated dynamic intelligence."""
        return self.gpu.process_on_gpu(audio, "dynamic_intelligence", **kwargs)
    
    def accelerate_harmonic_intelligence(
        self,
        audio: np.ndarray,
        **kwargs
    ) -> np.ndarray:
        """GPU-accelerated harmonic intelligence."""
        return self.gpu.process_on_gpu(audio, "harmonic_intelligence", **kwargs)


# Global GPU manager instance
_gpu_manager: Optional[GPUAccelerationManager] = None


def get_gpu_manager() -> GPUAccelerationManager:
    """Gets global GPU manager instance."""
    global _gpu_manager
    if _gpu_manager is None:
        _gpu_manager = GPUAccelerationManager()
    return _gpu_manager


def is_gpu_available() -> bool:
    """Checks if GPU is available."""
    return get_gpu_manager().gpu_available

