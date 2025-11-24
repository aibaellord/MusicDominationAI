"""
Modules 1.2-1.4: Audio Repair Systems
RNNoise integration, U-Net dereverb, and declipping
"""

from __future__ import annotations

from typing import Optional, Tuple
import numpy as np
import logging

logger = logging.getLogger(__name__)


class RNNoiseReducer:
    """
    Module 1.2: RNNoise-based noise reduction
    Real-time noise reduction using RNNoise model
    """
    
    def __init__(self, model_path: Optional[str] = None):
        self.model_path = model_path
        self.model = None
        self._load_model()
    
    def _load_model(self):
        """Load RNNoise model"""
        try:
            # Try to import rnnoise
            import rnnoise
            self.model = rnnoise.RNNoise()
            logger.info("RNNoise model loaded")
        except ImportError:
            logger.warning("RNNoise not available, using fallback")
            self.model = None
        except Exception as e:
            logger.warning(f"Failed to load RNNoise: {e}")
            self.model = None
    
    def reduce_noise(
        self,
        audio: np.ndarray,
        sr: int,
        strength: float = 1.0,
    ) -> np.ndarray:
        """
        Reduce noise in audio.
        
        Args:
            audio: Input audio
            sr: Sample rate
            strength: Reduction strength [0, 1]
            
        Returns:
            Denoised audio
        """
        if self.model is None:
            # Fallback: simple spectral subtraction
            return self._spectral_subtraction(audio, sr, strength)
        
        try:
            # Resample to 48kHz if needed (RNNoise requirement)
            if sr != 48000:
                import librosa
                audio_48k = librosa.resample(audio, orig_sr=sr, target_sr=48000)
            else:
                audio_48k = audio
            
            # Process with RNNoise
            denoised = self.model.process(audio_48k)
            
            # Resample back if needed
            if sr != 48000:
                import librosa
                denoised = librosa.resample(denoised, orig_sr=48000, target_sr=sr)
            
            # Blend with original based on strength
            if strength < 1.0:
                denoised = strength * denoised + (1 - strength) * audio
            
            return denoised.astype(np.float32)
        except Exception as e:
            logger.error(f"RNNoise processing failed: {e}")
            return self._spectral_subtraction(audio, sr, strength)
    
    def _spectral_subtraction(
        self,
        audio: np.ndarray,
        sr: int,
        strength: float,
    ) -> np.ndarray:
        """Fallback spectral subtraction method"""
        # Simple spectral subtraction
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Estimate noise floor (from quiet sections)
        noise_floor = np.percentile(magnitude, 10)
        
        # Subtract noise
        magnitude_clean = np.maximum(
            magnitude - strength * noise_floor,
            magnitude * 0.1
        )
        
        # Reconstruct
        fft_clean = magnitude_clean * np.exp(1j * phase)
        audio_clean = np.fft.irfft(fft_clean, n=len(audio))
        
        return audio_clean.astype(np.float32)


class UNetDereverb:
    """
    Module 1.3: U-Net-based dereverberation
    Neural dereverberation with context awareness
    """
    
    def __init__(self, model_path: Optional[str] = None):
        self.model_path = model_path
        self.model = None
        self._load_model()
    
    def _load_model(self):
        """Load U-Net dereverb model"""
        try:
            import torch
            # In production, load trained U-Net model
            logger.info("U-Net dereverb model placeholder loaded")
        except ImportError:
            logger.warning("PyTorch not available for U-Net dereverb")
        except Exception as e:
            logger.warning(f"Failed to load U-Net model: {e}")
    
    def dereverb(
        self,
        audio: np.ndarray,
        sr: int,
        strength: float = 1.0,
    ) -> np.ndarray:
        """
        Remove reverb from audio.
        
        Args:
            audio: Input audio
            sr: Sample rate
            strength: Dereverb strength [0, 1]
            
        Returns:
            Dereverbed audio
        """
        if self.model is None:
            # Fallback: simple high-pass filtering
            return self._simple_dereverb(audio, sr, strength)
        
        # In production, use U-Net model
        # For now, use fallback
        return self._simple_dereverb(audio, sr, strength)
    
    def _simple_dereverb(
        self,
        audio: np.ndarray,
        sr: int,
        strength: float,
    ) -> np.ndarray:
        """Simple dereverb using high-pass filtering"""
        from scipy import signal
        
        # High-pass filter to reduce low-frequency reverb
        nyquist = sr / 2
        cutoff = 80.0 * (1.0 - strength * 0.5)  # Adjustable cutoff
        b, a = signal.butter(4, cutoff / nyquist, 'high')
        audio_clean = signal.filtfilt(b, a, audio)
        
        # Blend with original
        if strength < 1.0:
            audio_clean = strength * audio_clean + (1 - strength) * audio
        
        return audio_clean.astype(np.float32)


class DeclipEngine:
    """
    Module 1.4: Sample-accurate declipping
    Harmonic reconstruction for clipped samples
    """
    
    def __init__(self, threshold: float = 0.95):
        self.threshold = threshold
    
    def declip(
        self,
        audio: np.ndarray,
        sr: int,
        threshold: Optional[float] = None,
    ) -> np.ndarray:
        """
        Remove clipping artifacts.
        
        Args:
            audio: Input audio
            sr: Sample rate
            threshold: Clipping threshold (default: 0.95)
            
        Returns:
            Declipped audio
        """
        threshold = threshold or self.threshold
        
        # Detect clipped samples
        clipped = np.abs(audio) >= threshold
        
        if not np.any(clipped):
            return audio.copy()
        
        # Harmonic reconstruction
        audio_clean = self._harmonic_reconstruction(audio, clipped, sr)
        
        return audio_clean.astype(np.float32)
    
    def _harmonic_reconstruction(
        self,
        audio: np.ndarray,
        clipped_mask: np.ndarray,
        sr: int,
    ) -> np.ndarray:
        """Reconstruct clipped samples using harmonic content"""
        audio_clean = audio.copy()
        
        # Find clipped regions
        clipped_regions = self._find_regions(clipped_mask)
        
        for start, end in clipped_regions:
            # Extract context around clipped region
            context_start = max(0, start - 1024)
            context_end = min(len(audio), end + 1024)
            context = audio[context_start:context_end]
            
            # Estimate fundamental frequency from context
            f0 = self._estimate_f0(context, sr)
            
            if f0 > 0:
                # Reconstruct using harmonic model
                reconstructed = self._reconstruct_harmonics(
                    context,
                    start - context_start,
                    end - context_start,
                    f0,
                    sr,
                )
                audio_clean[start:end] = reconstructed[start - context_start:end - context_start]
            else:
                # Fallback: linear interpolation
                if start > 0 and end < len(audio):
                    audio_clean[start:end] = np.linspace(
                        audio[start - 1],
                        audio[end],
                        end - start,
                    )
        
        return audio_clean
    
    def _find_regions(self, mask: np.ndarray) -> list:
        """Find contiguous regions in boolean mask"""
        regions = []
        in_region = False
        start = 0
        
        for i, clipped in enumerate(mask):
            if clipped and not in_region:
                start = i
                in_region = True
            elif not clipped and in_region:
                regions.append((start, i))
                in_region = False
        
        if in_region:
            regions.append((start, len(mask)))
        
        return regions
    
    def _estimate_f0(self, audio: np.ndarray, sr: int) -> float:
        """Estimate fundamental frequency"""
        try:
            import librosa
            f0, voiced_flag, _ = librosa.pyin(
                audio,
                fmin=librosa.note_to_hz('C2'),
                fmax=librosa.note_to_hz('C7'),
                sr=sr,
            )
            f0_clean = f0[voiced_flag]
            if len(f0_clean) > 0:
                return float(np.median(f0_clean))
        except Exception:
            pass
        return 0.0
    
    def _reconstruct_harmonics(
        self,
        context: np.ndarray,
        start: int,
        end: int,
        f0: float,
        sr: int,
    ) -> np.ndarray:
        """Reconstruct clipped region using harmonic model"""
        # Simplified harmonic reconstruction
        # In production, use more sophisticated method
        
        # Generate harmonic template
        duration = (end - start) / sr
        t = np.linspace(0, duration, end - start)
        
        # Simple sine wave reconstruction (placeholder)
        reconstructed = np.sin(2 * np.pi * f0 * t) * 0.5
        
        # Match amplitude to surrounding context
        if start > 0 and end < len(context):
            amp = np.mean(np.abs(context[start - 100:start]))
            reconstructed = reconstructed * amp
        
        return reconstructed.astype(np.float32)







