"""
Advanced Analytics and Reporting
Generate detailed processing reports with visualizations.
"""

from __future__ import annotations

from typing import Dict, Any, List, Optional
import numpy as np
import json
from datetime import datetime
from pathlib import Path

import librosa
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns

from dsp.psychoacoustics import lufs_integrated, lufs_momentary, lufs_short_term
from dsp.limiter import compute_true_peak


class ProcessingReport:
    """
    Generate comprehensive processing reports.
    """
    
    def __init__(self, output_dir: Optional[str] = None):
        self.output_dir = Path(output_dir) if output_dir else Path("reports")
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_report(
        self,
        audio_before: np.ndarray,
        audio_after: np.ndarray,
        sr: int,
        config: Dict[str, Any],
        metadata: Optional[Dict[str, Any]] = None,
        job_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Generate comprehensive processing report.
        
        Returns:
            Dict with report data and file paths
        """
        job_id = job_id or datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Compute metrics
        metrics = self._compute_metrics(audio_before, audio_after, sr)
        
        # Generate visualizations
        viz_paths = self._generate_visualizations(
            audio_before, audio_after, sr, job_id
        )
        
        # Generate JSON report
        report = {
            "job_id": job_id,
            "timestamp": datetime.now().isoformat(),
            "config": config,
            "metadata": metadata or {},
            "metrics": metrics,
            "visualizations": viz_paths,
        }
        
        report_path = self.output_dir / f"{job_id}_report.json"
        with open(report_path, "w") as f:
            json.dump(report, f, indent=2, default=str)
        
        return report
    
    def _compute_metrics(
        self,
        audio_before: np.ndarray,
        audio_after: np.ndarray,
        sr: int,
    ) -> Dict[str, Any]:
        """Compute comprehensive metrics"""
        if audio_before.ndim > 1:
            audio_before = np.mean(audio_before, axis=1)
        if audio_after.ndim > 1:
            audio_after = np.mean(audio_after, axis=1)
        
        # LUFS metrics
        lufs_before = lufs_integrated(audio_before, sr)
        lufs_after = lufs_integrated(audio_after, sr)
        
        # True peak
        tp_before = compute_true_peak(audio_before, sr)
        tp_after = compute_true_peak(audio_after, sr)
        
        # RMS
        rms_before = float(np.sqrt(np.mean(audio_before ** 2)))
        rms_after = float(np.sqrt(np.mean(audio_after ** 2)))
        
        # Dynamic range
        dr_before = float(np.max(audio_before) - np.min(audio_before))
        dr_after = float(np.max(audio_after) - np.min(audio_after))
        
        # Spectral features
        spectral_centroid_before = librosa.feature.spectral_centroid(y=audio_before, sr=sr)[0]
        spectral_centroid_after = librosa.feature.spectral_centroid(y=audio_after, sr=sr)[0]
        
        # Crest factor
        peak_before = np.max(np.abs(audio_before))
        peak_after = np.max(np.abs(audio_after))
        crest_before = float(peak_before / (rms_before + 1e-8))
        crest_after = float(peak_after / (rms_after + 1e-8))
        
        return {
            "lufs": {
                "before": lufs_before,
                "after": lufs_after,
                "change": lufs_after - lufs_before if (lufs_before and lufs_after) else None,
            },
            "true_peak": {
                "before": tp_before,
                "after": tp_after,
                "change": tp_after - tp_before,
            },
            "rms": {
                "before": rms_before,
                "after": rms_after,
                "change": rms_after - rms_before,
            },
            "dynamic_range": {
                "before": dr_before,
                "after": dr_after,
                "change": dr_after - dr_before,
            },
            "spectral_centroid": {
                "before": float(np.mean(spectral_centroid_before)),
                "after": float(np.mean(spectral_centroid_after)),
                "change": float(np.mean(spectral_centroid_after) - np.mean(spectral_centroid_before)),
            },
            "crest_factor": {
                "before": crest_before,
                "after": crest_after,
                "change": crest_after - crest_before,
            },
        }
    
    def _generate_visualizations(
        self,
        audio_before: np.ndarray,
        audio_after: np.ndarray,
        sr: int,
        job_id: str,
    ) -> Dict[str, str]:
        """Generate visualization plots"""
        if audio_before.ndim > 1:
            audio_before = np.mean(audio_before, axis=1)
        if audio_after.ndim > 1:
            audio_after = np.mean(audio_after, axis=1)
        
        paths = {}
        
        # 1. Waveform comparison
        paths["waveform"] = self._plot_waveform_comparison(
            audio_before, audio_after, sr, job_id
        )
        
        # 2. Spectrogram comparison
        paths["spectrogram"] = self._plot_spectrogram_comparison(
            audio_before, audio_after, sr, job_id
        )
        
        # 3. LUFS over time
        paths["lufs_timeline"] = self._plot_lufs_timeline(
            audio_before, audio_after, sr, job_id
        )
        
        # 4. Frequency response
        paths["frequency_response"] = self._plot_frequency_response(
            audio_before, audio_after, sr, job_id
        )
        
        return paths
    
    def _plot_waveform_comparison(
        self,
        audio_before: np.ndarray,
        audio_after: np.ndarray,
        sr: int,
        job_id: str,
    ) -> str:
        """Plot waveform comparison"""
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 6))
        
        time_before = np.arange(len(audio_before)) / sr
        time_after = np.arange(len(audio_after)) / sr
        
        ax1.plot(time_before, audio_before, alpha=0.7, label="Before")
        ax1.set_title("Waveform - Before Processing")
        ax1.set_xlabel("Time (s)")
        ax1.set_ylabel("Amplitude")
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        
        ax2.plot(time_after, audio_after, alpha=0.7, color="green", label="After")
        ax2.set_title("Waveform - After Processing")
        ax2.set_xlabel("Time (s)")
        ax2.set_ylabel("Amplitude")
        ax2.grid(True, alpha=0.3)
        ax2.legend()
        
        plt.tight_layout()
        path = self.output_dir / f"{job_id}_waveform.png"
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()
        
        return str(path)
    
    def _plot_spectrogram_comparison(
        self,
        audio_before: np.ndarray,
        audio_after: np.ndarray,
        sr: int,
        job_id: str,
    ) -> str:
        """Plot spectrogram comparison"""
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
        
        # Before
        S_before = librosa.stft(audio_before, n_fft=2048, hop_length=512)
        S_db_before = librosa.amplitude_to_db(np.abs(S_before))
        librosa.display.specshow(
            S_db_before,
            sr=sr,
            hop_length=512,
            x_axis="time",
            y_axis="hz",
            ax=ax1,
        )
        ax1.set_title("Spectrogram - Before Processing")
        
        # After
        S_after = librosa.stft(audio_after, n_fft=2048, hop_length=512)
        S_db_after = librosa.amplitude_to_db(np.abs(S_after))
        librosa.display.specshow(
            S_db_after,
            sr=sr,
            hop_length=512,
            x_axis="time",
            y_axis="hz",
            ax=ax2,
        )
        ax2.set_title("Spectrogram - After Processing")
        
        plt.tight_layout()
        path = self.output_dir / f"{job_id}_spectrogram.png"
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()
        
        return str(path)
    
    def _plot_lufs_timeline(
        self,
        audio_before: np.ndarray,
        audio_after: np.ndarray,
        sr: int,
        job_id: str,
    ) -> str:
        """Plot LUFS over time"""
        # Compute momentary LUFS
        lufs_m_before = lufs_momentary(audio_before, sr)
        lufs_m_after = lufs_momentary(audio_after, sr)
        
        time_before = np.arange(len(lufs_m_before)) * 0.4  # 400ms windows
        time_after = np.arange(len(lufs_m_after)) * 0.4
        
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.plot(time_before, lufs_m_before, alpha=0.7, label="Before", linewidth=2)
        ax.plot(time_after, lufs_m_after, alpha=0.7, label="After", linewidth=2, color="green")
        ax.axhline(y=-14.0, color='r', linestyle='--', label="Target (-14 LUFS)")
        ax.set_xlabel("Time (s)")
        ax.set_ylabel("LUFS")
        ax.set_title("LUFS Over Time")
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        path = self.output_dir / f"{job_id}_lufs_timeline.png"
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()
        
        return str(path)
    
    def _plot_frequency_response(
        self,
        audio_before: np.ndarray,
        audio_after: np.ndarray,
        sr: int,
        job_id: str,
    ) -> str:
        """Plot frequency response comparison"""
        # Compute FFT
        fft_before = np.fft.rfft(audio_before)
        fft_after = np.fft.rfft(audio_after)
        freqs = np.fft.rfftfreq(len(audio_before), 1.0 / sr)
        
        magnitude_before = np.abs(fft_before)
        magnitude_after = np.abs(fft_after)
        
        # Convert to dB
        db_before = 20 * np.log10(magnitude_before + 1e-10)
        db_after = 20 * np.log10(magnitude_after + 1e-10)
        
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.semilogx(freqs[1:], db_before[1:], alpha=0.7, label="Before", linewidth=2)
        ax.semilogx(freqs[1:], db_after[1:], alpha=0.7, label="After", linewidth=2, color="green")
        ax.set_xlabel("Frequency (Hz)")
        ax.set_ylabel("Magnitude (dB)")
        ax.set_title("Frequency Response")
        ax.set_xlim(20, 20000)
        ax.legend()
        ax.grid(True, alpha=0.3, which="both")
        
        plt.tight_layout()
        path = self.output_dir / f"{job_id}_frequency_response.png"
        plt.savefig(path, dpi=150, bbox_inches='tight')
        plt.close()
        
        return str(path)

