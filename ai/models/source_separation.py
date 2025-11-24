"""
Source Separation with Demucs/HTDemucs integration and caching.
"""

from __future__ import annotations

from typing import Dict, Optional
import os
import hashlib
import pickle

import numpy as np
import torch
import torchaudio

try:
    import demucs.api
    DEMUCS_AVAILABLE = True
except ImportError:
    DEMUCS_AVAILABLE = False

from ai.utils import get_cache_dir


class SourceSeparator:
    """
    Source separation using Demucs/HTDemucs with caching.
    Supports: vocals, drums, bass, other
    """

    def __init__(self, model_name: str = "htdemucs", device: Optional[str] = None):
        """
        Args:
            model_name: "htdemucs" (default, best quality) or "demucs"
            device: "cuda", "cpu", or None (auto-detect)
        """
        self.model_name = model_name
        self.stems = ["vocals", "drums", "bass", "other"]
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.model = None
        self.cache_dir = os.path.join(get_cache_dir(), "stems")
        os.makedirs(self.cache_dir, exist_ok=True)

        if DEMUCS_AVAILABLE:
            try:
                # Load model (lazy load on first use)
                self._load_model()
            except Exception as e:
                import logging
                logger = logging.getLogger(__name__)
                logger.warning(f"Could not load Demucs model: {e}")
                # Try to install demucs if not available
                try:
                    import subprocess
                    import sys
                    logger.info("Attempting to install demucs...")
                    subprocess.check_call([sys.executable, "-m", "pip", "install", "demucs"])
                    self._load_model()
                    logger.info("Demucs installed and loaded successfully")
                except Exception as install_error:
                    logger.error(f"Failed to install demucs: {install_error}")
                    DEMUCS_AVAILABLE = False

    def _load_model(self):
        """Lazy load Demucs model"""
        if self.model is None and DEMUCS_AVAILABLE:
            self.model = demucs.api.load_model(self.model_name, device=self.device)

    def _cache_key(self, audio: np.ndarray, sr: int) -> str:
        """Generate cache key from audio hash"""
        # Use first 1 second for hash (fast)
        sample = audio[:sr] if len(audio) > sr else audio
        h = hashlib.sha256(sample.tobytes()).hexdigest()
        return f"{h}_{len(audio)}_{sr}"

    def _load_cache(self, cache_key: str) -> Optional[Dict[str, np.ndarray]]:
        """Load cached stems if available"""
        cache_path = os.path.join(self.cache_dir, f"{cache_key}.pkl")
        if os.path.exists(cache_path):
            try:
                with open(cache_path, "rb") as f:
                    return pickle.load(f)
            except Exception:
                pass
        return None

    def _save_cache(self, cache_key: str, stems: Dict[str, np.ndarray]):
        """Save stems to cache"""
        cache_path = os.path.join(self.cache_dir, f"{cache_key}.pkl")
        try:
            with open(cache_path, "wb") as f:
                pickle.dump(stems, f)
        except Exception:
            pass

    def separate(self, audio: np.ndarray, sr: int, use_cache: bool = True) -> Dict[str, np.ndarray]:
        """
        Separate audio into stems.
        
        Args:
            audio: Input audio (mono or stereo), shape (n_samples,) or (n_samples, n_channels)
            sr: Sample rate
            use_cache: Whether to use cached results
            
        Returns:
            Dict mapping stem names to separated audio arrays
        """
        # Normalize to stereo
        if audio.ndim == 1:
            audio_stereo = np.stack([audio, audio], axis=1)
        else:
            audio_stereo = audio

        # Check cache
        if use_cache:
            cache_key = self._cache_key(audio_stereo, sr)
            cached = self._load_cache(cache_key)
            if cached is not None:
                return cached

        # Separate using Demucs or fallback
        if DEMUCS_AVAILABLE and self.model is not None:
            stems = self._separate_demucs(audio_stereo, sr)
        else:
            stems = self._separate_fallback(audio_stereo, sr)

        # Cache result
        if use_cache:
            self._save_cache(cache_key, stems)

        return stems

    def _separate_demucs(self, audio: np.ndarray, sr: int) -> Dict[str, np.ndarray]:
        """Separate using Demucs API"""
        self._load_model()
        if self.model is None:
            return self._separate_fallback(audio, sr)

        # Convert to torch tensor
        if sr != self.model.sample_rate:
            # Resample if needed
            audio_tensor = torch.from_numpy(audio).float()
            if audio_tensor.ndim == 1:
                audio_tensor = audio_tensor.unsqueeze(0)
            resampler = torchaudio.transforms.Resample(sr, self.model.sample_rate)
            audio_tensor = resampler(audio_tensor)
            sr_actual = self.model.sample_rate
        else:
            audio_tensor = torch.from_numpy(audio).float()
            if audio_tensor.ndim == 1:
                audio_tensor = audio_tensor.unsqueeze(0)
            sr_actual = sr

        # Separate
        with torch.no_grad():
            sources = demucs.api.separate(self.model, audio_tensor, device=self.device)

        # Convert back to numpy and resample if needed
        stems = {}
        for i, stem_name in enumerate(self.stems):
            stem_audio = sources[i].cpu().numpy()
            if sr_actual != sr:
                # Resample back
                stem_tensor = torch.from_numpy(stem_audio).float()
                resampler = torchaudio.transforms.Resample(sr_actual, sr)
                stem_tensor = resampler(stem_tensor)
                stem_audio = stem_tensor.numpy()
            stems[stem_name] = stem_audio.astype(np.float32)

        return stems

    def _separate_fallback(self, audio: np.ndarray, sr: int) -> Dict[str, np.ndarray]:
        """
        Fallback: naive frequency-based splitting (placeholder).
        In production, this should be replaced with a trained model or better heuristics.
        """
        if audio.ndim == 1:
            mono = audio
        else:
            mono = np.mean(audio, axis=1)

        n = len(mono)
        # Simple band-splitting (very naive, just for placeholder)
        fft = np.fft.rfft(mono)
        freqs = np.fft.rfftfreq(n, 1.0 / sr)

        # Split frequency bands
        vocals_mask = (freqs >= 200) & (freqs <= 4000)
        drums_mask = (freqs >= 60) & (freqs <= 8000)
        bass_mask = (freqs >= 20) & (freqs <= 250)
        other_mask = ~(vocals_mask | drums_mask | bass_mask)

        stems = {}
        for name, mask in [
            ("vocals", vocals_mask),
            ("drums", drums_mask),
            ("bass", bass_mask),
            ("other", other_mask),
        ]:
            fft_stem = fft.copy()
            fft_stem[~mask] = 0
            stem_mono = np.fft.irfft(fft_stem, n=n).astype(np.float32)
            # Replicate to stereo if input was stereo
            if audio.ndim > 1:
                stems[name] = np.stack([stem_mono, stem_mono], axis=1)
            else:
                stems[name] = stem_mono

        return stems
