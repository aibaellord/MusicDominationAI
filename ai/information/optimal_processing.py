"""
Information-Theoretic Optimal Processing
Applies Shannon entropy and Kolmogorov complexity to minimize information loss.
Processes audio while preserving maximum information content.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple
import numpy as np
from scipy import signal
from scipy.stats import entropy as scipy_entropy
import librosa


class InformationTheoreticProcessor:
    """
    Processes audio while preserving maximum information content.
    Uses Shannon entropy and Kolmogorov complexity principles.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.information_history = []
    
    def calculate_shannon_entropy(
        self,
        audio: np.ndarray,
        method: str = "histogram",
    ) -> float:
        """
        Calculate Shannon entropy of audio signal.
        
        Measures information content in bits.
        
        Args:
            audio: Input audio
            method: "histogram" or "spectral"
            
        Returns:
            Shannon entropy in bits
        """
        if method == "histogram":
            # Histogram-based entropy
            # Discretize audio
            n_bins = 256
            hist, _ = np.histogram(audio, bins=n_bins, range=(-1.0, 1.0))
            
            # Normalize to probabilities
            prob = hist / (np.sum(hist) + 1e-10)
            prob = prob[prob > 0]  # Remove zeros
            
            # Calculate entropy
            entropy = -np.sum(prob * np.log2(prob + 1e-10))
            
        else:  # spectral
            # Spectral entropy
            stft = librosa.stft(audio, n_fft=2048, hop_length=512)
            magnitude = np.abs(stft)
            
            # Normalize to probabilities
            prob = magnitude / (np.sum(magnitude) + 1e-10)
            prob = prob[prob > 0]
            
            # Calculate entropy
            entropy = -np.sum(prob * np.log2(prob + 1e-10))
        
        return float(entropy)
    
    def calculate_mutual_information(
        self,
        input_audio: np.ndarray,
        output_audio: np.ndarray,
    ) -> float:
        """
        Calculate mutual information between input and output.
        
        Measures how much information is preserved.
        
        Args:
            input_audio: Original audio
            output_audio: Processed audio
            
        Returns:
            Mutual information in bits
        """
        # Ensure same length
        min_length = min(len(input_audio), len(output_audio))
        input_audio = input_audio[:min_length]
        output_audio = output_audio[:min_length]
        
        # Discretize
        n_bins = 128
        input_hist, _ = np.histogram(input_audio, bins=n_bins, range=(-1.0, 1.0))
        output_hist, _ = np.histogram(output_audio, bins=n_bins, range=(-1.0, 1.0))
        
        # Joint histogram
        joint_hist, _, _ = np.histogram2d(
            input_audio, output_audio,
            bins=n_bins,
            range=[[-1.0, 1.0], [-1.0, 1.0]]
        )
        
        # Normalize to probabilities
        input_prob = input_hist / (np.sum(input_hist) + 1e-10)
        output_prob = output_hist / (np.sum(output_hist) + 1e-10)
        joint_prob = joint_hist / (np.sum(joint_hist) + 1e-10)
        
        # Calculate mutual information: I(X;Y) = H(X) + H(Y) - H(X,Y)
        h_x = -np.sum(input_prob[input_prob > 0] * np.log2(input_prob[input_prob > 0] + 1e-10))
        h_y = -np.sum(output_prob[output_prob > 0] * np.log2(output_prob[output_prob > 0] + 1e-10))
        h_xy = -np.sum(joint_prob[joint_prob > 0] * np.log2(joint_prob[joint_prob > 0] + 1e-10))
        
        mutual_info = h_x + h_y - h_xy
        
        return float(mutual_info)
    
    def estimate_kolmogorov_complexity(
        self,
        audio: np.ndarray,
        method: str = "compression",
    ) -> float:
        """
        Estimate Kolmogorov complexity (simplest representation).
        
        Lower complexity = simpler, more compressible signal.
        
        Args:
            audio: Input audio
            method: "compression" or "lz77"
            
        Returns:
            Estimated complexity (normalized 0-1)
        """
        if method == "compression":
            # Use compression ratio as complexity estimate
            # More compressible = lower complexity
            try:
                import zlib
                audio_bytes = audio.astype(np.float32).tobytes()
                compressed = zlib.compress(audio_bytes)
                compression_ratio = len(compressed) / len(audio_bytes)
                complexity = 1.0 - compression_ratio  # Higher compression = lower complexity
            except:
                # Fallback: use variance as complexity proxy
                complexity = np.var(audio)
        else:
            # LZ77-based estimate
            # Convert to discrete symbols
            quantized = np.round(audio * 127).astype(int) + 128
            quantized = np.clip(quantized, 0, 255)
            
            # Simple LZ77-like complexity
            complexity = self._lz77_complexity(quantized)
        
        return float(complexity)
    
    def _lz77_complexity(
        self,
        sequence: np.ndarray,
    ) -> float:
        """Estimate complexity using LZ77-like algorithm."""
        # Simplified LZ77 complexity
        seen = set()
        complexity = 0
        
        window_size = 100
        for i in range(len(sequence)):
            # Look for matches in window
            window_start = max(0, i - window_size)
            window = tuple(sequence[window_start:i])
            
            if window in seen:
                continue  # Can be compressed
            else:
                seen.add(window)
                complexity += 1
        
        # Normalize
        complexity = complexity / len(sequence)
        return complexity
    
    def process_with_information_preservation(
        self,
        audio: np.ndarray,
        processing_func: callable,
        min_information_preservation: float = 0.95,
    ) -> Tuple[np.ndarray, Dict]:
        """
        Process audio while preserving minimum information.
        
        Args:
            audio: Input audio
            processing_func: Function to apply (audio -> processed_audio)
            min_information_preservation: Minimum information to preserve (0-1)
            
        Returns:
            (processed_audio, information_metrics)
        """
        # Calculate input information
        input_entropy = self.calculate_shannon_entropy(audio)
        input_complexity = self.estimate_kolmogorov_complexity(audio)
        
        # Apply processing
        processed = processing_func(audio)
        
        # Calculate output information
        output_entropy = self.calculate_shannon_entropy(processed)
        output_complexity = self.estimate_kolmogorov_complexity(processed)
        
        # Calculate mutual information
        mutual_info = self.calculate_mutual_information(audio, processed)
        
        # Information preservation metrics
        entropy_preservation = output_entropy / (input_entropy + 1e-10)
        complexity_preservation = output_complexity / (input_complexity + 1e-10)
        mutual_info_normalized = mutual_info / (input_entropy + 1e-10)
        
        # Overall information preservation
        information_preservation = (
            entropy_preservation * 0.4 +
            complexity_preservation * 0.3 +
            mutual_info_normalized * 0.3
        )
        
        # Check if preservation is sufficient
        if information_preservation < min_information_preservation:
            # Adjust processing to preserve more information
            processed = self._adjust_for_preservation(
                audio,
                processed,
                min_information_preservation,
            )
            
            # Recalculate metrics
            output_entropy = self.calculate_shannon_entropy(processed)
            mutual_info = self.calculate_mutual_information(audio, processed)
            entropy_preservation = output_entropy / (input_entropy + 1e-10)
            mutual_info_normalized = mutual_info / (input_entropy + 1e-10)
            information_preservation = entropy_preservation * 0.7 + mutual_info_normalized * 0.3
        
        metrics = {
            "input_entropy": input_entropy,
            "output_entropy": output_entropy,
            "entropy_preservation": float(entropy_preservation),
            "mutual_information": mutual_info,
            "information_preservation": float(information_preservation),
            "information_loss": float(1.0 - information_preservation),
        }
        
        # Track information history
        self.information_history.append(metrics)
        
        return processed.astype(np.float32), metrics
    
    def _adjust_for_preservation(
        self,
        original: np.ndarray,
        processed: np.ndarray,
        target_preservation: float,
    ) -> np.ndarray:
        """Adjust processed audio to preserve more information."""
        # Blend original and processed to preserve information
        current_preservation = self._estimate_preservation(original, processed)
        
        if current_preservation < target_preservation:
            # Calculate blend factor
            blend_factor = (target_preservation - current_preservation) / (1.0 - current_preservation + 1e-10)
            blend_factor = np.clip(blend_factor, 0.0, 0.5)  # Don't blend too much
            
            # Blend
            adjusted = (1 - blend_factor) * processed + blend_factor * original
            
            return adjusted
        
        return processed
    
    def _estimate_preservation(
        self,
        original: np.ndarray,
        processed: np.ndarray,
    ) -> float:
        """Quick estimate of information preservation."""
        mutual_info = self.calculate_mutual_information(original, processed)
        orig_entropy = self.calculate_shannon_entropy(original)
        
        return mutual_info / (orig_entropy + 1e-10)
    
    def optimize_parameters_for_information(
        self,
        audio: np.ndarray,
        processing_func: callable,
        param_ranges: Dict[str, List[float]],
        target_preservation: float = 0.99,
    ) -> Dict[str, float]:
        """
        Optimize processing parameters to maximize information preservation.
        
        Args:
            audio: Input audio
            processing_func: Function that takes (audio, **params) -> processed
            param_ranges: Dict of parameter_name -> list of values to try
            target_preservation: Target information preservation level
            
        Returns:
            Optimal parameters
        """
        best_params = {}
        best_preservation = 0.0
        
        # Grid search (could be improved with Bayesian optimization)
        from itertools import product
        
        param_names = list(param_ranges.keys())
        param_values = list(param_ranges.values())
        
        for param_combo in product(*param_values):
            params = dict(zip(param_names, param_combo))
            
            # Process with these parameters
            processed = processing_func(audio, **params)
            
            # Calculate information preservation
            preservation = self._estimate_preservation(audio, processed)
            
            if preservation > best_preservation and preservation >= target_preservation:
                best_preservation = preservation
                best_params = params
        
        return best_params
    
    def get_information_report(self) -> Dict:
        """Get report of information preservation across processing."""
        if not self.information_history:
            return {}
        
        # Aggregate metrics
        avg_preservation = np.mean([
            m["information_preservation"] for m in self.information_history
        ])
        avg_loss = np.mean([
            m["information_loss"] for m in self.information_history
        ])
        
        return {
            "average_preservation": float(avg_preservation),
            "average_loss": float(avg_loss),
            "total_steps": len(self.information_history),
            "history": self.information_history,
        }








