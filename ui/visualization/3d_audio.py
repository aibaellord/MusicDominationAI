"""
3D Audio Visualization - Immersive Analytics
Advanced 3D visualization for audio analysis and understanding.
"""

from __future__ import annotations

from typing import Optional, Tuple, Dict, Any
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D


class Audio3DVisualizer:
    """3D visualization for audio"""
    
    def __init__(self):
        pass
    
    def visualize_spectrum_3d(
        self,
        audio: np.ndarray,
        sr: int,
        title: str = "3D Spectrum",
    ) -> plt.Figure:
        """
        Create 3D spectrogram visualization.
        
        Args:
            audio: Input audio
            sr: Sample rate
            title: Plot title
            
        Returns:
            Matplotlib figure
        """
        import librosa
        
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Compute STFT
        stft = librosa.stft(mono, n_fft=2048, hop_length=512)
        magnitude = np.abs(stft)
        
        # Create 3D plot
        fig = plt.figure(figsize=(12, 8))
        ax = fig.add_subplot(111, projection='3d')
        
        # Prepare data
        freqs = librosa.fft_frequencies(sr=sr, n_fft=2048)
        times = librosa.frames_to_time(np.arange(magnitude.shape[1]), sr=sr, hop_length=512)
        
        # Downsample for performance
        freq_step = max(1, len(freqs) // 100)
        time_step = max(1, len(times) // 200)
        
        freqs_sub = freqs[::freq_step]
        times_sub = times[::time_step]
        magnitude_sub = magnitude[::freq_step, ::time_step]
        
        # Create mesh
        X, Y = np.meshgrid(times_sub, freqs_sub)
        Z = 20 * np.log10(magnitude_sub + 1e-10)  # Convert to dB
        
        # Plot surface
        surf = ax.plot_surface(
            X, Y, Z,
            cmap='viridis',
            alpha=0.8,
            linewidth=0,
            antialiased=True,
        )
        
        ax.set_xlabel('Time (s)')
        ax.set_ylabel('Frequency (Hz)')
        ax.set_zlabel('Magnitude (dB)')
        ax.set_title(title)
        
        plt.colorbar(surf, ax=ax, shrink=0.5)
        
        return fig
    
    def visualize_stereo_field(
        self,
        audio: np.ndarray,
        sr: int,
        title: str = "Stereo Field",
    ) -> plt.Figure:
        """
        Visualize stereo field in 3D.
        
        Args:
            audio: Stereo audio
            sr: Sample rate
            title: Plot title
            
        Returns:
            Matplotlib figure
        """
        if audio.ndim < 2 or audio.shape[1] < 2:
            raise ValueError("Audio must be stereo")
        
        left = audio[:, 0]
        right = audio[:, 1]
        
        # Compute correlation over time
        window_size = int(0.1 * sr)  # 100ms windows
        num_windows = len(left) // window_size
        
        correlations = []
        times = []
        for i in range(num_windows):
            start = i * window_size
            end = start + window_size
            left_seg = left[start:end]
            right_seg = right[start:end]
            
            if np.std(left_seg) > 0 and np.std(right_seg) > 0:
                corr = np.corrcoef(left_seg, right_seg)[0, 1]
                correlations.append(corr)
                times.append(start / sr)
        
        # Create 3D plot
        fig = plt.figure(figsize=(12, 8))
        ax = fig.add_subplot(111, projection='3d')
        
        # Plot correlation over time
        times_array = np.array(times)
        correlations_array = np.array(correlations)
        
        # Color by correlation
        colors = plt.cm.RdYlGn((correlations_array + 1) / 2)  # -1 to 1 -> 0 to 1
        
        ax.scatter(
            times_array,
            correlations_array,
            np.zeros_like(times_array),
            c=correlations_array,
            cmap='RdYlGn',
            s=50,
            alpha=0.6,
        )
        
        ax.set_xlabel('Time (s)')
        ax.set_ylabel('Correlation')
        ax.set_zlabel('Z')
        ax.set_title(title)
        
        return fig
    
    def visualize_emotion_trajectory(
        self,
        emotion_trajectory: np.ndarray,
        times: np.ndarray,
        title: str = "Emotion Trajectory",
    ) -> plt.Figure:
        """
        Visualize emotion trajectory in 3D.
        
        Args:
            emotion_trajectory: [num_points, 4] emotion vectors
            times: Time points
            title: Plot title
            
        Returns:
            Matplotlib figure
        """
        fig = plt.figure(figsize=(12, 8))
        ax = fig.add_subplot(111, projection='3d')
        
        # Extract dimensions
        valence = emotion_trajectory[:, 0]
        arousal = emotion_trajectory[:, 1]
        tension = emotion_trajectory[:, 2]
        
        # Color by time
        colors = plt.cm.viridis(times / times.max())
        
        # Plot trajectory
        ax.scatter(valence, arousal, tension, c=colors, s=50, alpha=0.6)
        
        # Connect points
        ax.plot(valence, arousal, tension, alpha=0.3, color='gray')
        
        ax.set_xlabel('Valence')
        ax.set_ylabel('Arousal')
        ax.set_zlabel('Tension')
        ax.set_title(title)
        
        return fig


class ImmersiveAnalytics:
    """Immersive analytics dashboard"""
    
    def __init__(self):
        self.visualizer = Audio3DVisualizer()
    
    def create_comprehensive_dashboard(
        self,
        audio: np.ndarray,
        sr: int,
        analysis: Dict[str, Any],
    ) -> plt.Figure:
        """
        Create comprehensive 3D analytics dashboard.
        
        Args:
            audio: Input audio
            sr: Sample rate
            analysis: Analysis results
            
        Returns:
            Matplotlib figure with multiple subplots
        """
        fig = plt.figure(figsize=(20, 12))
        
        # 3D Spectrum
        ax1 = fig.add_subplot(2, 2, 1, projection='3d')
        self._plot_3d_spectrum(ax1, audio, sr)
        
        # Stereo Field
        if audio.ndim >= 2 and audio.shape[1] >= 2:
            ax2 = fig.add_subplot(2, 2, 2, projection='3d')
            self._plot_stereo_field(ax2, audio, sr)
        
        # Emotion Trajectory (if available)
        if 'emotion_trajectory' in analysis:
            ax3 = fig.add_subplot(2, 2, 3, projection='3d')
            self._plot_emotion_trajectory(ax3, analysis['emotion_trajectory'])
        
        # Quality Metrics
        ax4 = fig.add_subplot(2, 2, 4)
        self._plot_quality_metrics(ax4, analysis)
        
        plt.tight_layout()
        return fig
    
    def _plot_3d_spectrum(self, ax, audio: np.ndarray, sr: int):
        """Plot 3D spectrum"""
        import librosa
        
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        stft = librosa.stft(mono, n_fft=2048, hop_length=512)
        magnitude = np.abs(stft)
        
        freqs = librosa.fft_frequencies(sr=sr, n_fft=2048)
        times = librosa.frames_to_time(np.arange(magnitude.shape[1]), sr=sr, hop_length=512)
        
        # Downsample
        freq_step = max(1, len(freqs) // 50)
        time_step = max(1, len(times) // 100)
        
        X, Y = np.meshgrid(times[::time_step], freqs[::freq_step])
        Z = 20 * np.log10(magnitude[::freq_step, ::time_step] + 1e-10)
        
        ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
        ax.set_xlabel('Time (s)')
        ax.set_ylabel('Frequency (Hz)')
        ax.set_zlabel('Magnitude (dB)')
        ax.set_title('3D Spectrum')
    
    def _plot_stereo_field(self, ax, audio: np.ndarray, sr: int):
        """Plot stereo field"""
        # Simplified stereo field visualization
        ax.scatter([0], [0], [0], s=100, c='red', marker='o')
        ax.set_xlabel('Left-Right')
        ax.set_ylabel('Front-Back')
        ax.set_zlabel('Up-Down')
        ax.set_title('Stereo Field')
    
    def _plot_emotion_trajectory(self, ax, trajectory: np.ndarray):
        """Plot emotion trajectory"""
        if trajectory.shape[1] >= 3:
            ax.scatter(trajectory[:, 0], trajectory[:, 1], trajectory[:, 2], c=trajectory[:, 3], cmap='viridis')
            ax.set_xlabel('Valence')
            ax.set_ylabel('Arousal')
            ax.set_zlabel('Tension')
            ax.set_title('Emotion Trajectory')
    
    def _plot_quality_metrics(self, ax, analysis: Dict[str, Any]):
        """Plot quality metrics"""
        metrics = analysis.get('metering', {})
        
        if 'lufs' in metrics:
            lufs = metrics['lufs']
            ax.bar(['Integrated', 'Momentary', 'Short-term'], 
                   [lufs.get('integrated', 0), lufs.get('momentary', 0), lufs.get('short_term', 0)])
            ax.set_ylabel('LUFS')
            ax.set_title('Loudness Metrics')

