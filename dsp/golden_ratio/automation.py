"""
Golden Ratio Automation - Sacred Geometry
Musically pleasing automation curves using Golden Ratio and fractal patterns.
"""

from __future__ import annotations

from typing import List, Tuple, Optional, Dict, Any
import numpy as np
from dsp.golden_ratio import PHI


class GoldenRatioAutomation:
    """Generate automation curves using Golden Ratio"""
    
    def __init__(self, phi: float = PHI):
        self.phi = phi
    
    def generate_curve(
        self,
        duration: float,
        start_value: float,
        end_value: float,
        num_points: int = 1000,
        curve_type: str = "golden_spiral",
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Generate automation curve.
        
        Args:
            duration: Duration in seconds
            start_value: Starting value
            end_value: Ending value
            num_points: Number of points
            curve_type: "golden_spiral", "fibonacci", "phi_wave"
            
        Returns:
            (times, values) automation curve
        """
        times = np.linspace(0.0, duration, num_points)
        
        if curve_type == "golden_spiral":
            values = self._golden_spiral(times, start_value, end_value, duration)
        elif curve_type == "fibonacci":
            values = self._fibonacci_curve(times, start_value, end_value, duration)
        elif curve_type == "phi_wave":
            values = self._phi_wave(times, start_value, end_value, duration)
        else:
            # Linear fallback
            values = np.linspace(start_value, end_value, num_points)
        
        return times, values
    
    def _golden_spiral(
        self,
        times: np.ndarray,
        start: float,
        end: float,
        duration: float,
    ) -> np.ndarray:
        """Golden spiral curve"""
        # Spiral based on golden ratio
        normalized = times / duration
        angle = 2 * np.pi * normalized * self.phi
        radius = normalized
        
        # Spiral coordinates
        x = radius * np.cos(angle)
        y = radius * np.sin(angle)
        
        # Map to value range
        spiral_value = (x + 1) / 2  # Normalize to 0-1
        values = start + (end - start) * spiral_value
        
        return values
    
    def _fibonacci_curve(
        self,
        times: np.ndarray,
        start: float,
        end: float,
        duration: float,
    ) -> np.ndarray:
        """Fibonacci-based curve"""
        normalized = times / duration
        
        # Fibonacci sequence influence
        fib_sequence = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        fib_sum = sum(fib_sequence[:len(normalized)])
        
        # Create curve based on Fibonacci ratios
        values = np.zeros_like(normalized)
        for i, t in enumerate(normalized):
            # Use Fibonacci ratios for curve shape
            fib_idx = min(i % len(fib_sequence), len(fib_sequence) - 1)
            fib_ratio = fib_sequence[fib_idx] / fib_sum if fib_sum > 0 else 0
            
            # Apply to curve
            curve_value = t + fib_ratio * np.sin(2 * np.pi * t * self.phi)
            curve_value = np.clip(curve_value, 0.0, 1.0)
            values[i] = start + (end - start) * curve_value
        
        return values
    
    def _phi_wave(
        self,
        times: np.ndarray,
        start: float,
        end: float,
        duration: float,
    ) -> np.ndarray:
        """Phi-based wave modulation"""
        normalized = times / duration
        
        # Wave with phi frequency
        wave = np.sin(2 * np.pi * normalized * self.phi)
        
        # Combine with linear progression
        linear = normalized
        combined = 0.7 * linear + 0.3 * (wave + 1) / 2
        
        values = start + (end - start) * combined
        return values
    
    def generate_multi_parameter_automation(
        self,
        duration: float,
        parameters: Dict[str, Tuple[float, float]],
        curve_types: Optional[Dict[str, str]] = None,
        num_points: int = 1000,
    ) -> Dict[str, Tuple[np.ndarray, np.ndarray]]:
        """
        Generate automation for multiple parameters.
        
        Args:
            duration: Duration in seconds
            parameters: Dict of {param_name: (start_value, end_value)}
            curve_types: Optional dict of curve types per parameter
            num_points: Number of points
            
        Returns:
            Dict of {param_name: (times, values)}
        """
        if curve_types is None:
            curve_types = {param: "golden_spiral" for param in parameters.keys()}
        
        automation = {}
        for param_name, (start, end) in parameters.items():
            curve_type = curve_types.get(param_name, "golden_spiral")
            times, values = self.generate_curve(duration, start, end, num_points, curve_type)
            automation[param_name] = (times, values)
        
        return automation


class FractalAutomation:
    """Fractal-based automation patterns"""
    
    def __init__(self, phi: float = PHI):
        self.phi = phi
    
    def generate_fractal_curve(
        self,
        duration: float,
        base_value: float,
        amplitude: float,
        num_levels: int = 5,
        num_points: int = 1000,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Generate fractal automation curve.
        
        Args:
            duration: Duration in seconds
            base_value: Base value
            amplitude: Amplitude of variation
            num_levels: Number of fractal levels
            num_points: Number of points
            
        Returns:
            (times, values) automation curve
        """
        times = np.linspace(0.0, duration, num_points)
        values = np.full(num_points, base_value)
        
        # Add fractal detail at multiple scales
        for level in range(num_levels):
            scale = self.phi ** level
            frequency = scale / duration
            amplitude_level = amplitude / (self.phi ** level)
            
            # Add detail
            detail = amplitude_level * np.sin(2 * np.pi * frequency * times)
            values += detail
        
        return times, values
    
    def generate_self_similar_pattern(
        self,
        duration: float,
        pattern: List[float],
        num_iterations: int = 3,
        num_points: int = 1000,
    ) -> Tuple[np.ndarray, np.ndarray]:
        """
        Generate self-similar pattern using fractal iteration.
        
        Args:
            duration: Duration in seconds
            pattern: Base pattern (list of values)
            num_iterations: Number of iterations
            num_points: Number of points
            
        Returns:
            (times, values) automation curve
        """
        times = np.linspace(0.0, duration, num_points)
        
        # Start with base pattern
        current_pattern = np.array(pattern)
        current_length = len(current_pattern)
        
        # Iterate
        for _ in range(num_iterations):
            # Expand pattern using golden ratio
            new_length = int(current_length * self.phi)
            new_pattern = np.zeros(new_length)
            
            # Copy and vary
            for i in range(new_length):
                source_idx = int(i / self.phi) % current_length
                variation = 0.1 * np.sin(2 * np.pi * i / self.phi)
                new_pattern[i] = current_pattern[source_idx] + variation
            
            current_pattern = new_pattern
            current_length = new_length
        
        # Interpolate to target length
        from scipy import interpolate
        pattern_times = np.linspace(0.0, duration, len(current_pattern))
        interp_func = interpolate.interp1d(pattern_times, current_pattern, kind='cubic', fill_value='extrapolate')
        values = interp_func(times)
        
        return times, values


class SacredGeometryAutomation:
    """Complete sacred geometry automation system"""
    
    def __init__(self):
        self.golden_ratio = GoldenRatioAutomation()
        self.fractal = FractalAutomation()
    
    def create_musical_automation(
        self,
        duration: float,
        parameter_config: Dict[str, Dict[str, Any]],
        use_sacred_geometry: bool = True,
    ) -> Dict[str, Tuple[np.ndarray, np.ndarray]]:
        """
        Create musically pleasing automation.
        
        Args:
            duration: Duration in seconds
            parameter_config: Dict of {param_name: {start, end, curve_type, ...}}
            use_sacred_geometry: Use Golden Ratio and fractals
            
        Returns:
            Dict of automation curves
        """
        if not use_sacred_geometry:
            # Linear automation
            automation = {}
            for param_name, config in parameter_config.items():
                start = config.get('start', 0.0)
                end = config.get('end', 1.0)
                times = np.linspace(0.0, duration, 1000)
                values = np.linspace(start, end, 1000)
                automation[param_name] = (times, values)
            return automation
        
        # Use sacred geometry
        automation = {}
        for param_name, config in parameter_config.items():
            start = config.get('start', 0.0)
            end = config.get('end', 1.0)
            curve_type = config.get('curve_type', 'golden_spiral')
            use_fractal = config.get('use_fractal', False)
            
            if use_fractal:
                base_value = (start + end) / 2
                amplitude = abs(end - start) / 2
                times, values = self.fractal.generate_fractal_curve(
                    duration, base_value, amplitude
                )
            else:
                times, values = self.golden_ratio.generate_curve(
                    duration, start, end, curve_type=curve_type
                )
            
            automation[param_name] = (times, values)
        
        return automation

