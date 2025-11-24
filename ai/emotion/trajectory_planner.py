"""
Emotion Trajectory Control - Shape the Journey
Control emotional journey of track for compelling narratives.
"""

from __future__ import annotations

from typing import List, Dict, Any, Optional, Tuple
import numpy as np
from scipy import interpolate


class EmotionTrajectory:
    """
    Plan and control emotional trajectory of audio.
    """
    
    def __init__(
        self,
        duration: float,
        target_emotions: List[Tuple[float, np.ndarray]],
        sr: int = 44100,
    ):
        """
        Initialize emotion trajectory.
        
        Args:
            duration: Total duration in seconds
            target_emotions: List of (time, emotion_vector) tuples
            sr: Sample rate
        """
        self.duration = duration
        self.target_emotions = sorted(target_emotions, key=lambda x: x[0])
        self.sr = sr
        self.num_samples = int(duration * sr)
    
    def get_emotion_at_time(self, time: float) -> np.ndarray:
        """
        Get target emotion at specific time.
        
        Args:
            time: Time in seconds
            
        Returns:
            Emotion vector [valence, arousal, tension, clarity]
        """
        if not self.target_emotions:
            return np.array([0.5, 0.5, 0.5, 0.5], dtype=np.float32)
        
        # Clamp time
        time = np.clip(time, 0.0, self.duration)
        
        # Find surrounding points
        times = [t for t, _ in self.target_emotions]
        emotions = [e for _, e in self.target_emotions]
        
        if time <= times[0]:
            return emotions[0]
        if time >= times[-1]:
            return emotions[-1]
        
        # Interpolate
        emotion_array = np.array(emotions)
        
        # Interpolate each dimension
        interpolated = np.zeros(4, dtype=np.float32)
        for i in range(4):
            interp_func = interpolate.interp1d(times, emotion_array[:, i], kind='cubic')
            interpolated[i] = float(interp_func(time))
        
        return interpolated
    
    def get_trajectory(self, num_points: Optional[int] = None) -> Tuple[np.ndarray, np.ndarray]:
        """
        Get full emotion trajectory.
        
        Args:
            num_points: Number of points (default: based on duration)
            
        Returns:
            (times, emotions) where emotions is [num_points, 4]
        """
        if num_points is None:
            num_points = int(self.duration * 10)  # 10 points per second
        
        times = np.linspace(0.0, self.duration, num_points)
        emotions = np.array([self.get_emotion_at_time(t) for t in times])
        
        return times, emotions


class TensionBuilder:
    """
    Build tension and release in audio.
    """
    
    def __init__(self, duration: float, sr: int = 44100):
        self.duration = duration
        self.sr = sr
    
    def build_tension_curve(
        self,
        tension_points: List[Tuple[float, float]],
        release_point: float,
    ) -> np.ndarray:
        """
        Build tension curve with release.
        
        Args:
            tension_points: List of (time, tension) tuples
            release_point: Time of release (seconds)
            
        Returns:
            Tension curve [samples]
        """
        num_samples = int(self.duration * self.sr)
        tension_curve = np.zeros(num_samples, dtype=np.float32)
        
        # Build tension
        for i in range(len(tension_points) - 1):
            t1, tension1 = tension_points[i]
            t2, tension2 = tension_points[i + 1]
            
            start_idx = int(t1 * self.sr)
            end_idx = int(t2 * self.sr)
            
            # Linear interpolation
            tension_curve[start_idx:end_idx] = np.linspace(tension1, tension2, end_idx - start_idx)
        
        # Release
        release_idx = int(release_point * self.sr)
        if release_idx < num_samples:
            # Exponential decay after release
            decay_samples = num_samples - release_idx
            decay = np.exp(-np.linspace(0, 5, decay_samples))
            tension_curve[release_idx:] = tension_curve[release_idx] * decay
        
        return tension_curve
    
    def create_build_up(
        self,
        start_tension: float = 0.3,
        peak_tension: float = 0.9,
        build_duration: float = 30.0,
    ) -> np.ndarray:
        """
        Create tension build-up.
        
        Args:
            start_tension: Starting tension (0-1)
            peak_tension: Peak tension (0-1)
            build_duration: Duration of build (seconds)
            
        Returns:
            Tension curve
        """
        num_samples = int(build_duration * self.sr)
        tension = np.linspace(start_tension, peak_tension, num_samples)
        
        # Exponential curve for more dramatic build
        tension = start_tension + (peak_tension - start_tension) * (np.exp(np.linspace(0, 2, num_samples)) - 1) / (np.exp(2) - 1)
        
        return tension.astype(np.float32)


class EmotionController:
    """
    Control emotion trajectory during processing.
    """
    
    def __init__(self, trajectory: EmotionTrajectory):
        self.trajectory = trajectory
    
    def adjust_processing_params(
        self,
        base_params: Dict[str, Any],
        time: float,
    ) -> Dict[str, Any]:
        """
        Adjust processing parameters based on emotion at time.
        
        Args:
            base_params: Base processing parameters
            time: Current time
            
        Returns:
            Adjusted parameters
        """
        emotion = self.trajectory.get_emotion_at_time(time)
        valence, arousal, tension, clarity = emotion
        
        # Adjust parameters based on emotion
        adjusted = base_params.copy()
        
        # Valence affects saturation (positive = more saturation)
        adjusted['saturation_amount'] = base_params.get('saturation_amount', 0.3) * (0.5 + valence)
        
        # Arousal affects compression (high arousal = more compression)
        adjusted['comp_ratio'] = base_params.get('comp_ratio', 2.0) * (1.0 + arousal * 0.5)
        
        # Tension affects reverb (high tension = less reverb)
        adjusted['reverb_wet'] = base_params.get('reverb_wet', 0.2) * (1.0 - tension * 0.5)
        
        # Clarity affects EQ (high clarity = more presence)
        adjusted['eq_presence_gain'] = base_params.get('eq_presence_gain', 0.0) + clarity * 3.0
        
        return adjusted
    
    def create_emotion_automation(
        self,
        num_points: int = 100,
    ) -> Dict[str, np.ndarray]:
        """
        Create automation curves based on emotion trajectory.
        
        Args:
            num_points: Number of automation points
            
        Returns:
            Dict of parameter automation curves
        """
        times, emotions = self.trajectory.get_trajectory(num_points)
        
        automation = {
            'valence': emotions[:, 0],
            'arousal': emotions[:, 1],
            'tension': emotions[:, 2],
            'clarity': emotions[:, 3],
            'saturation': 0.3 * (0.5 + emotions[:, 0]),  # Based on valence
            'compression': 2.0 * (1.0 + emotions[:, 1] * 0.5),  # Based on arousal
            'reverb': 0.2 * (1.0 - emotions[:, 2] * 0.5),  # Based on tension
            'presence': emotions[:, 3] * 3.0,  # Based on clarity
        }
        
        return automation

