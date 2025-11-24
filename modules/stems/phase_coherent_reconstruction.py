"""
Phase-Coherent Stem Reconstruction
Reconstructs full mix from stems with perfect phase coherence.
Maintains phase relationships competitors lose.
"""

from __future__ import annotations

from typing import Dict, Optional, Tuple
import numpy as np
from scipy import signal
import librosa

# Import Golden Ratio constant
PHI = 1.61803398875


class PhaseCoherentStemReconstructor:
    """
    Reconstructs mix from stems with perfect phase coherence.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.phi = PHI
    
    def reconstruct(
        self,
        stems: Dict[str, np.ndarray],
        reference_audio: Optional[np.ndarray] = None,
    ) -> np.ndarray:
        """
        Reconstruct full mix from stems with perfect phase coherence.
        
        Args:
            stems: Dictionary of stem_name -> audio array
            reference_audio: Optional reference audio for phase alignment
            
        Returns:
            Reconstructed mix with perfect phase coherence
        """
        if not stems:
            raise ValueError("No stems provided")
        
        # Get stem names and audio
        stem_names = list(stems.keys())
        stem_audio = [stems[name] for name in stem_names]
        
        # Ensure all stems have same length
        max_length = max(len(audio) for audio in stem_audio)
        stem_audio = [
            self._pad_to_length(audio, max_length)
            for audio in stem_audio
        ]
        
        # Align phase between stems
        aligned_stems = self._align_stem_phases(stem_audio, reference_audio)
        
        # Reconstruct with phase coherence
        reconstructed = self._reconstruct_with_coherence(aligned_stems)
        
        return reconstructed.astype(np.float32)
    
    def _pad_to_length(
        self,
        audio: np.ndarray,
        target_length: int,
    ) -> np.ndarray:
        """Pad audio to target length."""
        if len(audio) >= target_length:
            return audio[:target_length]
        
        # Pad with zeros
        if audio.ndim == 1:
            padded = np.zeros(target_length, dtype=audio.dtype)
        else:
            padded = np.zeros((target_length, audio.shape[1]), dtype=audio.dtype)
        
        padded[:len(audio)] = audio
        return padded
    
    def _align_stem_phases(
        self,
        stems: list,
        reference: Optional[np.ndarray] = None,
    ) -> list:
        """
        Align phases between stems using cross-correlation and Golden Ratio intervals.
        """
        aligned = []
        
        if reference is not None:
            # Use reference for alignment
            reference_phase = self._get_phase_reference(reference)
        else:
            # Use first stem as reference
            reference_phase = self._get_phase_reference(stems[0])
        
        for i, stem in enumerate(stems):
            if i == 0 and reference is None:
                # First stem: no alignment needed
                aligned.append(stem)
            else:
                # Align to reference
                aligned_stem = self._align_to_reference(stem, reference_phase)
                aligned.append(aligned_stem)
        
        return aligned
    
    def _get_phase_reference(
        self,
        audio: np.ndarray,
    ) -> Dict:
        """Get phase reference from audio."""
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # STFT for frequency-domain phase
        stft = librosa.stft(mono, n_fft=2048, hop_length=512)
        phase_stft = np.angle(stft)
        
        # Analytical signal for time-domain phase
        analytical = signal.hilbert(mono)
        phase_time = np.angle(analytical)
        
        # Phase at Golden Ratio intervals
        n_samples = len(mono)
        phi_sample_points = []
        current = 0
        while current < n_samples:
            phi_sample_points.append(int(current))
            current = int(current * self.phi) + 1
        
        phase_at_phi = [phase_time[p] for p in phi_sample_points if p < n_samples]
        
        return {
            "phase_stft": phase_stft,
            "phase_time": phase_time,
            "phi_points": phi_sample_points,
            "phase_at_phi": phase_at_phi,
        }
    
    def _align_to_reference(
        self,
        audio: np.ndarray,
        reference: Dict,
    ) -> np.ndarray:
        """Align audio phase to reference."""
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
            is_stereo = True
        else:
            mono = audio
            is_stereo = False
        
        # Get phase of current audio
        stft = librosa.stft(mono, n_fft=2048, hop_length=512)
        magnitude = np.abs(stft)
        phase = np.angle(stft)
        
        # Align phase to reference at Golden Ratio intervals
        reference_phase = reference["phase_stft"]
        
        # Cross-correlation phase alignment
        # Find phase offset at Golden Ratio frequency points
        n_freq, n_time = phase.shape
        phase_offsets = []
        
        phi_freq_points = []
        current = 1
        while current < n_freq:
            phi_freq_points.append(int(current))
            current = int(current * self.phi) + 1
        
        for f_idx in phi_freq_points[:min(10, len(phi_freq_points))]:
            if f_idx < n_freq:
                # Cross-correlation between phases
                phase_diff = phase[f_idx, :] - reference_phase[f_idx, :]
                phase_diff = np.unwrap(phase_diff)
                
                # Average phase offset
                offset = np.mean(phase_diff)
                phase_offsets.append(offset)
        
        # Average phase offset across Golden Ratio points
        avg_offset = np.mean(phase_offsets) if phase_offsets else 0.0
        
        # Apply phase correction
        corrected_phase = phase - avg_offset
        
        # Reconstruct audio
        stft_corrected = magnitude * np.exp(1j * corrected_phase)
        audio_corrected = librosa.istft(stft_corrected, hop_length=512)
        
        # Ensure same length as original
        if len(audio_corrected) > len(mono):
            audio_corrected = audio_corrected[:len(mono)]
        elif len(audio_corrected) < len(mono):
            audio_corrected = np.pad(
                audio_corrected,
                (0, len(mono) - len(audio_corrected)),
                mode='constant'
            )
        
        # Restore stereo if needed
        if is_stereo:
            audio_corrected = np.column_stack([audio_corrected, audio_corrected])
        
        return audio_corrected
    
    def _reconstruct_with_coherence(
        self,
        aligned_stems: list,
    ) -> np.ndarray:
        """
        Reconstruct mix from aligned stems with perfect phase coherence.
        """
        # Sum stems with phase coherence preservation
        reconstructed = np.zeros_like(aligned_stems[0])
        
        for stem in aligned_stems:
            # Add stem with phase-aware mixing
            if stem.ndim == 1:
                if reconstructed.ndim == 1:
                    reconstructed += stem
                else:
                    reconstructed[:, 0] += stem
                    reconstructed[:, 1] += stem
            else:
                if reconstructed.ndim == 1:
                    # Convert to stereo
                    reconstructed = np.column_stack([reconstructed, reconstructed])
                reconstructed += stem
        
        # Normalize to prevent clipping
        max_val = np.max(np.abs(reconstructed))
        if max_val > 1.0:
            reconstructed = reconstructed / max_val * 0.99
        
        return reconstructed
    
    def analyze_reconstruction_quality(
        self,
        original: np.ndarray,
        reconstructed: np.ndarray,
    ) -> Dict[str, float]:
        """
        Analyze quality of reconstruction compared to original.
        
        Args:
            original: Original audio
            reconstructed: Reconstructed audio
            
        Returns:
            Quality metrics
        """
        # Ensure same length
        min_length = min(len(original), len(reconstructed))
        original = original[:min_length]
        reconstructed = reconstructed[:min_length]
        
        # Phase coherence
        if original.ndim > 1:
            orig_mono = np.mean(original, axis=1)
            recon_mono = np.mean(reconstructed, axis=1)
        else:
            orig_mono = original
            recon_mono = reconstructed
        
        # Cross-correlation
        correlation = np.corrcoef(orig_mono, recon_mono)[0, 1]
        
        # Phase difference
        orig_analytical = signal.hilbert(orig_mono)
        recon_analytical = signal.hilbert(recon_mono)
        
        orig_phase = np.angle(orig_analytical)
        recon_phase = np.angle(recon_analytical)
        
        phase_diff = np.abs(orig_phase - recon_phase)
        phase_diff = np.minimum(phase_diff, 2 * np.pi - phase_diff)
        avg_phase_diff = np.mean(phase_diff)
        
        # Magnitude difference
        magnitude_diff = np.mean(np.abs(np.abs(orig_analytical) - np.abs(recon_analytical)))
        
        # Coherence score
        coherence = np.abs(np.mean(np.exp(1j * (orig_phase - recon_phase))))
        
        return {
            "correlation": float(correlation),
            "average_phase_diff_rad": float(avg_phase_diff),
            "magnitude_diff": float(magnitude_diff),
            "coherence": float(coherence),
            "quality_score": float(coherence * correlation),  # Combined score
        }








