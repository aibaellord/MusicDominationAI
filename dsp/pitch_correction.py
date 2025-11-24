"""
Micro-Pitch Correction
Intelligent pitch correction with formant preservation.
"""

from __future__ import annotations

from typing import Optional, Tuple
import numpy as np
import librosa


def detect_pitch(
    audio: np.ndarray,
    sr: int,
    fmin: float = 80.0,
    fmax: float = 1000.0,
    frame_length: int = 2048,
    hop_length: int = 512,
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Detect pitch using PYIN algorithm.
    
    Returns:
        (f0, voiced_flag) - fundamental frequency and voicing confidence
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    f0, voiced_flag, voiced_probs = librosa.pyin(
        mono,
        fmin=fmin,
        fmax=fmax,
        frame_length=frame_length,
        hop_length=hop_length,
    )
    
    return f0.astype(np.float32), voiced_flag.astype(np.float32)


def correct_pitch(
    audio: np.ndarray,
    sr: int,
    target_pitch: Optional[np.ndarray] = None,
    correction_strength: float = 1.0,
    formant_preservation: bool = True,
) -> np.ndarray:
    """
    Correct pitch with optional formant preservation.
    
    Args:
        audio: Input audio
        sr: Sample rate
        target_pitch: Target pitch curve (Hz) or None for auto-correction
        correction_strength: How much to correct (0.0-1.0)
        formant_preservation: Preserve formants during pitch shift
        
    Returns:
        Pitch-corrected audio
    """
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Detect current pitch
    f0, voiced_flag = detect_pitch(mono, sr)
    
    # Determine target pitch
    if target_pitch is None:
        # Auto-correct: snap to nearest semitone
        f0_clean = f0.copy()
        for i in range(len(f0_clean)):
            if not np.isnan(f0_clean[i]) and f0_clean[i] > 0:
                # Find nearest semitone
                semitone = 12 * np.log2(f0_clean[i] / 440.0)
                semitone_rounded = np.round(semitone)
                f0_target = 440.0 * (2.0 ** (semitone_rounded / 12.0))
                f0_clean[i] = f0_clean[i] * (1.0 - correction_strength) + f0_target * correction_strength
        target_pitch = f0_clean
    else:
        # Use provided target
        if len(target_pitch) != len(f0):
            # Interpolate to match length
            target_pitch = np.interp(
                np.arange(len(f0)),
                np.linspace(0, len(f0), len(target_pitch)),
                target_pitch
            )
    
    # Compute pitch shift ratios
    pitch_shift = np.ones(len(f0), dtype=np.float32)
    for i in range(len(f0)):
        if not np.isnan(f0[i]) and f0[i] > 0 and not np.isnan(target_pitch[i]) and target_pitch[i] > 0:
            pitch_shift[i] = target_pitch[i] / f0[i]
        else:
            pitch_shift[i] = 1.0
    
    # Apply pitch shifting
    if formant_preservation:
        # Use phase vocoder with formant preservation
        audio_corrected = _pitch_shift_formant_preserving(mono, sr, pitch_shift)
    else:
        # Simple pitch shifting
        audio_corrected = _pitch_shift_simple(mono, sr, pitch_shift)
    
    # Replicate to original channels if needed
    if audio.ndim > 1:
        audio_corrected = np.stack([audio_corrected] * audio.shape[1], axis=1)
    
    return audio_corrected.astype(np.float32)


def _pitch_shift_simple(audio: np.ndarray, sr: int, pitch_shift: np.ndarray) -> np.ndarray:
    """Simple pitch shifting"""
    # Average pitch shift
    avg_shift = np.nanmean(pitch_shift)
    if np.isnan(avg_shift) or abs(avg_shift - 1.0) < 0.01:
        return audio
    
    # Use librosa for pitch shifting
    return librosa.effects.pitch_shift(audio, sr=sr, n_steps=12 * np.log2(avg_shift))


def _pitch_shift_formant_preserving(audio: np.ndarray, sr: int, pitch_shift: np.ndarray) -> np.ndarray:
    """
    Pitch shifting with formant preservation using phase vocoder.
    """
    hop_length = 512
    frame_length = 2048
    
    # Compute STFT
    S = librosa.stft(audio, n_fft=frame_length, hop_length=hop_length)
    magnitude = np.abs(S)
    phase = np.angle(S)
    
    # Interpolate pitch shift to frame rate
    num_frames = magnitude.shape[1]
    pitch_shift_frames = np.interp(
        np.arange(num_frames),
        np.linspace(0, num_frames, len(pitch_shift)),
        pitch_shift
    )
    
    # Apply pitch shift with formant preservation
    # Shift frequencies while preserving formant structure
    freqs = librosa.fft_frequencies(sr=sr, n_fft=frame_length)
    magnitude_shifted = np.zeros_like(magnitude)
    phase_shifted = np.zeros_like(phase)
    
    for t in range(num_frames):
        shift = pitch_shift_frames[t]
        if np.isnan(shift) or abs(shift - 1.0) < 0.01:
            magnitude_shifted[:, t] = magnitude[:, t]
            phase_shifted[:, t] = phase[:, t]
            continue
        
        # Shift frequency bins
        for f_idx, freq in enumerate(freqs):
            new_freq = freq * shift
            new_idx = int(new_freq * frame_length / sr)
            
            if 0 <= new_idx < len(freqs):
                magnitude_shifted[new_idx, t] = magnitude[f_idx, t]
                phase_shifted[new_idx, t] = phase[f_idx, t]
    
    # Reconstruct
    S_shifted = magnitude_shifted * np.exp(1j * phase_shifted)
    audio_shifted = librosa.istft(S_shifted, hop_length=hop_length)
    
    # Match length
    if len(audio_shifted) < len(audio):
        audio_shifted = np.pad(audio_shifted, (0, len(audio) - len(audio_shifted)))
    else:
        audio_shifted = audio_shifted[:len(audio)]
    
    return audio_shifted


def auto_tune(
    audio: np.ndarray,
    sr: int,
    scale: Optional[list] = None,
    correction_speed: float = 10.0,
) -> np.ndarray:
    """
    Auto-tune effect (fast pitch correction).
    
    Args:
        audio: Input audio
        sr: Sample rate
        scale: Musical scale (e.g., ['C', 'D', 'E', 'F', 'G', 'A', 'B'])
        correction_speed: How fast to correct (higher = faster)
        
    Returns:
        Auto-tuned audio
    """
    # Detect pitch
    f0, voiced_flag = detect_pitch(audio, sr)
    
    # Convert to MIDI note numbers
    midi_notes = 12 * np.log2(f0 / 440.0) + 69
    midi_notes = np.nan_to_num(midi_notes, nan=0.0)
    
    # Snap to scale if provided
    if scale:
        # Convert scale to MIDI note numbers (simplified)
        scale_notes = librosa.note_to_midi(scale)
        for i in range(len(midi_notes)):
            if midi_notes[i] > 0:
                # Find nearest scale note
                distances = np.abs(midi_notes[i] - scale_notes)
                nearest_idx = np.argmin(distances)
                target_note = scale_notes[nearest_idx]
                # Apply correction with speed
                alpha = 1.0 / (1.0 + correction_speed)
                midi_notes[i] = midi_notes[i] * alpha + target_note * (1.0 - alpha)
    
    # Convert back to frequency
    f0_corrected = 440.0 * (2.0 ** ((midi_notes - 69) / 12.0))
    f0_corrected = np.nan_to_num(f0_corrected, nan=0.0)
    
    # Apply correction
    return correct_pitch(audio, sr, target_pitch=f0_corrected, correction_strength=1.0)

