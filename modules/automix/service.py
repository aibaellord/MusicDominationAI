"""
Automated Mixing Service
Fully automated mixing with intelligent stem balancing and spatial placement.
"""

from __future__ import annotations

from typing import Dict, Any, Optional, List
import numpy as np
import librosa

from modules.agents.orchestrator import AgentOrchestrator
from ai.models.source_separation import SourceSeparator
from ai.feature_extraction import extract_stem_features
from dsp.compression import adaptive_compress, MultiBandCompressor
from dsp.eq import apply_parametric_eq
from dsp.psychoacoustics import lufs_integrated


class AutoMixer:
    """
    Automated mixing engine with intelligent stem balancing.
    """
    
    def __init__(self):
        self.orchestrator = AgentOrchestrator()
        self.separator = SourceSeparator()
    
    def analyze_stems(self, stems: Dict[str, np.ndarray], sr: int) -> Dict[str, Dict[str, Any]]:
        """Analyze each stem for mixing decisions"""
        analysis = {}
        
        for stem_name, stem_audio in stems.items():
            if stem_audio.ndim > 1:
                mono = np.mean(stem_audio, axis=1)
            else:
                mono = stem_audio
            
            # Extract features
            rms = np.sqrt(np.mean(mono ** 2))
            peak = np.max(np.abs(mono))
            spectral_centroid = librosa.feature.spectral_centroid(y=mono, sr=sr)[0]
            spectral_centroid_mean = float(np.mean(spectral_centroid))
            
            # Detect frequency content
            fft = np.fft.rfft(mono)
            freqs = np.fft.rfftfreq(len(mono), 1.0 / sr)
            magnitude = np.abs(fft)
            
            # Frequency bands
            low_energy = np.sum(magnitude[freqs < 200])
            mid_energy = np.sum(magnitude[(freqs >= 200) & (freqs < 5000)])
            high_energy = np.sum(magnitude[freqs >= 5000])
            total_energy = low_energy + mid_energy + high_energy
            
            analysis[stem_name] = {
                "rms": float(rms),
                "peak": float(peak),
                "spectral_centroid": spectral_centroid_mean,
                "low_energy_ratio": float(low_energy / (total_energy + 1e-8)),
                "mid_energy_ratio": float(mid_energy / (total_energy + 1e-8)),
                "high_energy_ratio": float(high_energy / (total_energy + 1e-8)),
            }
        
        return analysis
    
    def compute_stem_balance(
        self,
        stems: Dict[str, np.ndarray],
        analysis: Dict[str, Dict[str, Any]],
        target_lufs: float = -14.0,
    ) -> Dict[str, float]:
        """
        Compute optimal gain for each stem to achieve balanced mix.
        
        Returns:
            Dict mapping stem names to gain values (linear)
        """
        # Target RMS for each stem (based on stem type)
        target_rms = {
            "vocals": 0.3,
            "drums": 0.25,
            "bass": 0.2,
            "other": 0.15,
        }
        
        gains = {}
        for stem_name, stem_analysis in analysis.items():
            current_rms = stem_analysis["rms"]
            target = target_rms.get(stem_name, 0.2)
            
            if current_rms > 1e-8:
                gain = target / current_rms
                # Limit gain adjustments
                gain = np.clip(gain, 0.1, 3.0)
            else:
                gain = 1.0
            
            gains[stem_name] = float(gain)
        
        return gains
    
    def apply_stem_processing(
        self,
        stems: Dict[str, np.ndarray],
        sr: int,
        analysis: Dict[str, Dict[str, Any]],
    ) -> Dict[str, np.ndarray]:
        """Apply stem-specific processing"""
        processed = {}
        
        for stem_name, stem_audio in stems.items():
            stem_analysis = analysis[stem_name]
            processed_audio = stem_audio.copy()
            
            # Stem-specific EQ
            eq_bands = self._get_stem_eq(stem_name, stem_analysis)
            if eq_bands:
                processed_audio = apply_parametric_eq(processed_audio, sr, eq_bands)
            
            # Stem-specific compression
            comp_config = self._get_stem_compression(stem_name, stem_analysis)
            if comp_config:
                processed_audio = adaptive_compress(processed_audio, sr, comp_config)
            
            processed[stem_name] = processed_audio
        
        return processed
    
    def _get_stem_eq(self, stem_name: str, analysis: Dict[str, Any]) -> List[Dict[str, float]]:
        """Get EQ bands for stem"""
        bands = []
        
        if stem_name == "vocals":
            # Boost presence (2-5kHz)
            bands.append({"f0": 3000.0, "q": 1.5, "gain_db": 2.0})
            # Cut mud (200-400Hz)
            bands.append({"f0": 300.0, "q": 1.0, "gain_db": -1.0})
        elif stem_name == "drums":
            # Boost punch (80-120Hz)
            bands.append({"f0": 100.0, "q": 2.0, "gain_db": 3.0})
            # Boost attack (2-5kHz)
            bands.append({"f0": 3000.0, "q": 1.5, "gain_db": 2.0})
        elif stem_name == "bass":
            # Boost fundamental (60-100Hz)
            bands.append({"f0": 80.0, "q": 2.0, "gain_db": 2.0})
            # Cut mud (200-400Hz)
            bands.append({"f0": 300.0, "q": 1.0, "gain_db": -2.0})
        elif stem_name == "other":
            # Gentle high-shelf for clarity
            bands.append({"f0": 5000.0, "q": 0.7, "gain_db": 1.0})
        
        return bands
    
    def _get_stem_compression(self, stem_name: str, analysis: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Get compression config for stem"""
        if stem_name == "vocals":
            return {
                "threshold": -12.0,
                "ratio": 3.0,
                "attack": 0.003,
                "release": 0.1,
            }
        elif stem_name == "drums":
            return {
                "threshold": -10.0,
                "ratio": 4.0,
                "attack": 0.001,
                "release": 0.05,
            }
        elif stem_name == "bass":
            return {
                "threshold": -14.0,
                "ratio": 2.5,
                "attack": 0.005,
                "release": 0.15,
            }
        return None
    
    def mix(
        self,
        audio: np.ndarray,
        sr: int,
        target_lufs: float = -14.0,
        separate_stems: bool = True,
    ) -> tuple[np.ndarray, Dict[str, Any]]:
        """
        Perform automated mixing.
        
        Returns:
            (mixed_audio, metadata)
        """
        # Separate stems if needed
        if separate_stems:
            stems = self.separator.separate(audio, sr, use_cache=True)
        else:
            # Assume stems are already separated
            stems = {"vocals": audio, "drums": audio, "bass": audio, "other": audio}
        
        # Analyze stems
        analysis = self.analyze_stems(stems, sr)
        
        # Compute balance
        gains = self.compute_stem_balance(stems, analysis, target_lufs)
        
        # Apply gains
        balanced_stems = {}
        for stem_name, stem_audio in stems.items():
            gain = gains.get(stem_name, 1.0)
            balanced_stems[stem_name] = stem_audio * gain
        
        # Apply processing
        processed_stems = self.apply_stem_processing(balanced_stems, sr, analysis)
        
        # Sum stems
        mixed = sum(processed_stems.values())
        if mixed.ndim > 1:
            mixed = np.mean(mixed, axis=0) if mixed.shape[0] > 1 else mixed[0]
        
        # Normalize to target LUFS
        current_lufs = lufs_integrated(mixed, sr)
        if current_lufs is not None:
            gain_db = target_lufs - current_lufs
            gain_linear = 10.0 ** (gain_db / 20.0)
            mixed = mixed * gain_linear
        
        # Prevent clipping
        peak = np.max(np.abs(mixed))
        if peak > 0.95:
            mixed = mixed / peak * 0.95
        
        metadata = {
            "stems_processed": list(stems.keys()),
            "gains": gains,
            "final_lufs": lufs_integrated(mixed, sr),
            "analysis": analysis,
        }
        
        return mixed.astype(np.float32), metadata

