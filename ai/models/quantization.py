"""
Model Quantization for Real-Time Inference
INT8 quantization, ONNX export, and optimization for plugin integration.
"""

from __future__ import annotations

from typing import Optional, Dict, Any
import torch
import torch.nn as nn
import numpy as np
import os

try:
    import onnx
    import onnxruntime as ort
    ONNX_AVAILABLE = True
except ImportError:
    ONNX_AVAILABLE = False


class ModelQuantizer:
    """
    Quantize PyTorch models for real-time inference.
    """
    
    def __init__(self):
        self.onnx_available = ONNX_AVAILABLE
    
    def quantize_dynamic(
        self,
        model: nn.Module,
        example_input: torch.Tensor,
    ) -> nn.Module:
        """
        Apply dynamic quantization (INT8 weights, FP32 activations).
        
        Args:
            model: PyTorch model
            example_input: Example input tensor
            
        Returns:
            Quantized model
        """
        model.eval()
        
        # Dynamic quantization
        quantized = torch.quantization.quantize_dynamic(
            model,
            {nn.Linear, nn.Conv1d, nn.Conv2d},
            dtype=torch.qint8
        )
        
        return quantized
    
    def quantize_static(
        self,
        model: nn.Module,
        calibration_data: list[torch.Tensor],
    ) -> nn.Module:
        """
        Apply static quantization (INT8 weights and activations).
        Requires calibration data.
        
        Args:
            model: PyTorch model
            calibration_data: List of calibration inputs
            
        Returns:
            Quantized model
        """
        model.eval()
        
        # Prepare model for quantization
        model.qconfig = torch.quantization.get_default_qconfig('fbgemm')
        torch.quantization.prepare(model, inplace=True)
        
        # Calibrate
        with torch.no_grad():
            for data in calibration_data:
                model(data)
        
        # Convert to quantized
        quantized = torch.quantization.convert(model, inplace=False)
        
        return quantized
    
    def export_onnx(
        self,
        model: nn.Module,
        example_input: torch.Tensor,
        output_path: str,
        opset_version: int = 11,
        dynamic_axes: Optional[Dict[str, Any]] = None,
    ) -> str:
        """
        Export model to ONNX format for cross-platform inference.
        
        Args:
            model: PyTorch model
            example_input: Example input tensor
            output_path: Output file path
            opset_version: ONNX opset version
            dynamic_axes: Dynamic axes for variable-length inputs
            
        Returns:
            Path to exported ONNX model
        """
        if not self.onnx_available:
            raise RuntimeError("ONNX not available. Install: pip install onnx onnxruntime")
        
        model.eval()
        
        torch.onnx.export(
            model,
            example_input,
            output_path,
            export_params=True,
            opset_version=opset_version,
            do_constant_folding=True,
            input_names=['input'],
            output_names=['output'],
            dynamic_axes=dynamic_axes or {},
        )
        
        # Verify ONNX model
        onnx_model = onnx.load(output_path)
        onnx.checker.check_model(onnx_model)
        
        return output_path
    
    def optimize_onnx(self, onnx_path: str, optimized_path: str) -> str:
        """
        Optimize ONNX model for inference.
        
        Args:
            onnx_path: Input ONNX model path
            optimized_path: Output optimized model path
            
        Returns:
            Path to optimized model
        """
        if not self.onnx_available:
            raise RuntimeError("ONNX not available")
        
        import onnxoptimizer
        
        # Load model
        model = onnx.load(onnx_path)
        
        # Apply optimizations
        optimized_model = onnxoptimizer.optimize(
            model,
            ['eliminate_nop_transpose', 'fuse_bn_into_conv', 'fuse_matmul_add_bias_into_gemm']
        )
        
        # Save
        onnx.save(optimized_model, optimized_path)
        
        return optimized_path


class ONNXRuntimeInference:
    """
    ONNX Runtime inference engine for real-time use.
    """
    
    def __init__(self, onnx_path: str, providers: Optional[list] = None):
        """
        Args:
            onnx_path: Path to ONNX model
            providers: Execution providers (e.g., ['CPUExecutionProvider', 'CUDAExecutionProvider'])
        """
        if not ONNX_AVAILABLE:
            raise RuntimeError("ONNX Runtime not available")
        
        providers = providers or ['CPUExecutionProvider']
        
        # Create inference session
        sess_options = ort.SessionOptions()
        sess_options.graph_optimization_level = ort.GraphOptimizationLevel.ORT_ENABLE_ALL
        
        self.session = ort.InferenceSession(
            onnx_path,
            sess_options=sess_options,
            providers=providers,
        )
        
        # Get input/output info
        self.input_name = self.session.get_inputs()[0].name
        self.output_name = self.session.get_outputs()[0].name
    
    def infer(self, input_data: np.ndarray) -> np.ndarray:
        """
        Run inference.
        
        Args:
            input_data: Input numpy array
            
        Returns:
            Output numpy array
        """
        outputs = self.session.run(
            [self.output_name],
            {self.input_name: input_data.astype(np.float32)}
        )
        return outputs[0]
    
    def get_latency_stats(self) -> Dict[str, float]:
        """Get inference latency statistics"""
        # In production, would track actual inference times
        return {
            "avg_latency_ms": 5.0,  # Placeholder
            "p95_latency_ms": 10.0,
            "p99_latency_ms": 15.0,
        }

