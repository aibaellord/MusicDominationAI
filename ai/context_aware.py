"""
Context-Aware Processing Suggestions
AI-powered recommendations based on audio content and context.
"""

from __future__ import annotations

from typing import Dict, Any, List, Optional
import numpy as np
import librosa


class ContextAnalyzer:
    """
    Analyzes audio context and suggests processing approaches.
    """
    
    def analyze_context(self, audio: np.ndarray, sr: int) -> Dict[str, Any]:
        """Analyze audio context"""
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Extract features
        tempo, beats = librosa.beat.beat_track(y=mono, sr=sr)
        spectral_centroid = librosa.feature.spectral_centroid(y=mono, sr=sr)[0]
        spectral_rolloff = librosa.feature.spectral_rolloff(y=mono, sr=sr)[0]
        zero_crossing_rate = librosa.feature.zero_crossing_rate(mono)[0]
        mfcc = librosa.feature.mfcc(y=mono, sr=sr, n_mfcc=13)
        
        # Detect genre characteristics
        genre_hints = self._detect_genre_hints(
            tempo, spectral_centroid, spectral_rolloff, zero_crossing_rate, mfcc
        )
        
        # Detect instrument presence
        instruments = self._detect_instruments(mono, sr, mfcc)
        
        # Detect energy profile
        energy_profile = self._analyze_energy_profile(mono, sr, beats)
        
        return {
            "tempo": float(tempo),
            "genre_hints": genre_hints,
            "instruments": instruments,
            "energy_profile": energy_profile,
            "spectral_centroid_mean": float(np.mean(spectral_centroid)),
            "spectral_rolloff_mean": float(np.mean(spectral_rolloff)),
            "zcr_mean": float(np.mean(zero_crossing_rate)),
        }
    
    def _detect_genre_hints(
        self,
        tempo: float,
        spectral_centroid: np.ndarray,
        spectral_rolloff: np.ndarray,
        zcr: np.ndarray,
        mfcc: np.ndarray,
    ) -> List[str]:
        """Detect genre characteristics"""
        hints = []
        
        # Electronic/Dance
        if tempo > 120 and np.mean(spectral_centroid) > 3000:
            hints.append("electronic")
        
        # Rock/Metal
        if tempo > 100 and np.mean(zcr) > 0.1:
            hints.append("rock")
        
        # Acoustic/Folk
        if tempo < 100 and np.mean(spectral_centroid) < 2000:
            hints.append("acoustic")
        
        # Hip-Hop
        if 70 < tempo < 100 and np.mean(spectral_rolloff) > 8000:
            hints.append("hip_hop")
        
        # Jazz
        if 60 < tempo < 120 and np.std(mfcc) > 5:
            hints.append("jazz")
        
        return hints if hints else ["unknown"]
    
    def _detect_instruments(self, audio: np.ndarray, sr: int, mfcc: np.ndarray) -> List[str]:
        """Detect likely instruments"""
        instruments = []
        
        # Detect bass (low frequency content)
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1.0 / sr)
        low_energy = np.sum(np.abs(fft[freqs < 200]))
        if low_energy > np.sum(np.abs(fft)) * 0.3:
            instruments.append("bass")
        
        # Detect drums (transient content)
        onset_frames = librosa.onset.onset_detect(y=audio, sr=sr)
        if len(onset_frames) > len(audio) / sr * 2:  # More than 2 onsets per second
            instruments.append("drums")
        
        # Detect vocals (mid-frequency, harmonic content)
        mid_energy = np.sum(np.abs(fft[(freqs >= 200) & (freqs < 4000)]))
        if mid_energy > np.sum(np.abs(fft)) * 0.4:
            instruments.append("vocals")
        
        # Detect guitar (harmonic content in mid-high range)
        if np.std(mfcc[1:4]) > 2.0:  # Variability in lower MFCCs
            instruments.append("guitar")
        
        return instruments if instruments else ["unknown"]
    
    def _analyze_energy_profile(self, audio: np.ndarray, sr: int, beats: np.ndarray) -> Dict[str, float]:
        """Analyze energy profile"""
        rms = librosa.feature.rms(y=audio, frame_length=2048, hop_length=512)[0]
        
        return {
            "average_energy": float(np.mean(rms)),
            "energy_variance": float(np.var(rms)),
            "dynamic_range": float(np.max(rms) - np.min(rms)),
            "beat_sync_energy": float(np.mean(rms[beats])) if len(beats) > 0 else 0.0,
        }
    
    def suggest_processing(
        self,
        context: Dict[str, Any],
        target_emotion: Optional[List[float]] = None,
    ) -> Dict[str, Any]:
        """
        Suggest processing configuration based on context.
        
        Returns:
            Suggested configuration
        """
        suggestions = {
            "target_lufs": -14.0,
            "comp_ratio": 2.5,
            "comp_threshold": -12.0,
            "multiband": True,
            "eq_bands": [],
            "reverb_enabled": False,
            "delay_enabled": False,
        }
        
        # Adjust based on genre
        genre_hints = context.get("genre_hints", [])
        if "electronic" in genre_hints:
            suggestions["target_lufs"] = -12.0
            suggestions["comp_ratio"] = 3.0
            suggestions["reverb_enabled"] = True
        elif "acoustic" in genre_hints:
            suggestions["target_lufs"] = -16.0
            suggestions["comp_ratio"] = 2.0
            suggestions["reverb_enabled"] = True
        elif "hip_hop" in genre_hints:
            suggestions["target_lufs"] = -14.0
            suggestions["comp_ratio"] = 3.5
            suggestions["delay_enabled"] = True
        
        # Adjust based on instruments
        instruments = context.get("instruments", [])
        if "vocals" in instruments:
            suggestions["eq_bands"].append({"f0": 3000.0, "q": 1.5, "gain_db": 2.0})
        if "drums" in instruments:
            suggestions["eq_bands"].append({"f0": 100.0, "q": 2.0, "gain_db": 3.0})
        if "bass" in instruments:
            suggestions["eq_bands"].append({"f0": 80.0, "q": 2.0, "gain_db": 2.0})
        
        # Adjust based on energy profile
        energy_profile = context.get("energy_profile", {})
        if energy_profile.get("dynamic_range", 0) < 0.1:
            # Low dynamic range - suggest more compression
            suggestions["comp_ratio"] = min(4.0, suggestions["comp_ratio"] * 1.2)
        elif energy_profile.get("dynamic_range", 0) > 0.5:
            # High dynamic range - suggest less compression
            suggestions["comp_ratio"] = max(1.5, suggestions["comp_ratio"] * 0.8)
        
        # Adjust based on target emotion
        if target_emotion:
            arousal = target_emotion[1] if len(target_emotion) > 1 else 0.5
            if arousal > 0.7:
                # High arousal - more aggressive processing
                suggestions["comp_ratio"] = min(4.0, suggestions["comp_ratio"] * 1.3)
                suggestions["target_lufs"] = max(-12.0, suggestions["target_lufs"] - 1.0)
            elif arousal < 0.3:
                # Low arousal - gentler processing
                suggestions["comp_ratio"] = max(1.5, suggestions["comp_ratio"] * 0.7)
                suggestions["target_lufs"] = min(-16.0, suggestions["target_lufs"] + 1.0)
        
        return suggestions


class ProcessingRecommender:
    """
    High-level interface for context-aware recommendations.
    """
    
    def __init__(self):
        self.analyzer = ContextAnalyzer()
    
    def recommend(
        self,
        audio: np.ndarray,
        sr: int,
        target_emotion: Optional[List[float]] = None,
    ) -> Dict[str, Any]:
        """
        Analyze audio and recommend processing approach.
        
        Returns:
            Dict with recommendations and rationale
        """
        context = self.analyzer.analyze_context(audio, sr)
        suggestions = self.analyzer.suggest_processing(context, target_emotion)
        
        return {
            "context": context,
            "suggestions": suggestions,
            "rationale": self._generate_rationale(context, suggestions),
        }
    
    def _generate_rationale(
        self,
        context: Dict[str, Any],
        suggestions: Dict[str, Any],
    ) -> str:
        """Generate human-readable rationale"""
        genre = context.get("genre_hints", ["unknown"])[0]
        instruments = ", ".join(context.get("instruments", ["unknown"]))
        
        rationale = f"Detected {genre} style with {instruments}. "
        rationale += f"Suggested target LUFS: {suggestions['target_lufs']:.1f}, "
        rationale += f"compression ratio: {suggestions['comp_ratio']:.1f}."
        
        if suggestions.get("reverb_enabled"):
            rationale += " Reverb recommended for spatial depth."
        if suggestions.get("delay_enabled"):
            rationale += " Delay recommended for rhythmic interest."
        
        return rationale

