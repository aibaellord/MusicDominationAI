"""
Chaos Theory Natural Variation Engine
Uses Lorenz attractors and Lyapunov exponents for natural-sounding variations.
Creates variations that sound human, not algorithmic.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple
import numpy as np
from scipy.integrate import odeint


class ChaosVariationEngine:
    """
    Generates natural-sounding variations using chaos theory.
    """
    
    def __init__(self):
        self.phi = 1.61803398875
    
    def generate_lorenz_attractor(
        self,
        duration: float,
        sr: int = 44100,
        sigma: float = 10.0,
        rho: float = 28.0,
        beta: float = 8.0 / 3.0,
    ) -> np.ndarray:
        """
        Generate modulation pattern using Lorenz attractor.
        
        Args:
            duration: Duration in seconds
            sr: Sample rate
            sigma, rho, beta: Lorenz parameters
            
        Returns:
            Modulation pattern
        """
        def lorenz_system(state, t):
            x, y, z = state
            dxdt = sigma * (y - x)
            dydt = x * (rho - z) - y
            dzdt = x * y - beta * z
            return [dxdt, dydt, dzdt]
        
        # Initial conditions
        initial = [1.0, 1.0, 1.0]
        
        # Time points
        t = np.linspace(0, duration, int(duration * sr))
        
        # Solve ODE
        solution = odeint(lorenz_system, initial, t)
        
        # Extract x component for modulation
        modulation = solution[:, 0]
        
        # Normalize
        modulation = (modulation - modulation.min()) / (modulation.max() - modulation.min() + 1e-10)
        modulation = modulation * 2.0 - 1.0  # Scale to [-1, 1]
        
        return modulation.astype(np.float32)
    
    def calculate_lyapunov_exponent(
        self,
        trajectory: np.ndarray,
    ) -> float:
        """
        Calculate Lyapunov exponent for variation intensity.
        
        Args:
            trajectory: Time series data
            
        Returns:
            Lyapunov exponent
        """
        # Simplified Lyapunov exponent calculation
        # Full implementation would use more sophisticated methods
        
        # Calculate divergence rate
        differences = np.diff(trajectory)
        divergence = np.abs(differences)
        
        # Average divergence
        avg_divergence = np.mean(divergence)
        
        # Lyapunov exponent (simplified)
        lyapunov = np.log(avg_divergence + 1e-10)
        
        return float(lyapunov)
    
    def generate_natural_automation(
        self,
        duration: float,
        sr: int = 44100,
        variation_intensity: float = 0.5,
    ) -> np.ndarray:
        """
        Generate natural-sounding automation curve.
        
        Args:
            duration: Duration in seconds
            sr: Sample rate
            variation_intensity: Intensity of variation (0-1)
            
        Returns:
            Automation curve
        """
        # Generate Lorenz attractor
        lorenz = self.generate_lorenz_attractor(duration, sr)
        
        # Calculate Lyapunov exponent
        lyapunov = self.calculate_lyapunov_exponent(lorenz)
        
        # Scale by variation intensity
        automation = lorenz * variation_intensity
        
        # Add Golden Ratio-based smoothing
        automation = self._apply_phi_smoothing(automation, sr)
        
        return automation.astype(np.float32)
    
    def _apply_phi_smoothing(
        self,
        signal: np.ndarray,
        sr: int,
    ) -> np.ndarray:
        """Apply Golden Ratio-based smoothing."""
        # Smooth using Golden Ratio time constant
        phi_time = 1.0 / (self.phi * sr)  # Golden Ratio time constant
        
        from scipy.ndimage import gaussian_filter1d
        smoothed = gaussian_filter1d(signal, sigma=phi_time * sr)
        
        return smoothed








