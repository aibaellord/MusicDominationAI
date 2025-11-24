"""
Advanced Pipeline Integration
Integrates all advanced features into the main processing pipeline.
"""

from __future__ import annotations

from typing import Dict, Any, Optional, List
import numpy as np
import soundfile as sf

from dsp.noise_reduction import adaptive_noise_reduction
from dsp.deessing import adaptive_deess
from dsp.pitch_correction import correct_pitch, auto_tune
from dsp.saturation import adaptive_saturation
from modules.restoration.noise_reduction import restore_audio, restore_complete
from modules.podcast.speech_enhancement import enhance_podcast
from modules.genre.processing_chains import process_by_genre
from dsp.metering import comprehensive_metering
from ai.models.engagement_predictor import EngagementPredictorProcessor
from ai.models.motif_engine import MotifEngine
from ai.optimization.surrogate import NeuralSurrogate


class AdvancedPipeline:
    """
    Advanced processing pipeline that integrates all features.
    """
    
    def __init__(self):
        self.engagement_predictor = EngagementPredictorProcessor()
        self.motif_engine = MotifEngine()
        self.surrogate = NeuralSurrogate()
    
    def process_with_restoration(
        self,
        audio: np.ndarray,
        sr: int,
        restore: bool = True,
        remove_noise: bool = True,
        remove_clicks: bool = True,
        remove_hum: bool = True,
    ) -> np.ndarray:
        """
        Process audio with restoration.
        
        Args:
            audio: Input audio
            sr: Sample rate
            restore: Enable restoration
            remove_noise: Remove noise
            remove_clicks: Remove clicks
            remove_hum: Remove hum
            
        Returns:
            Restored audio
        """
        if restore:
            return restore_complete(
                audio, sr,
                remove_noise=remove_noise,
                remove_clicks=remove_clicks,
                remove_hum=remove_hum,
            )
        return audio
    
    def process_with_enhancement(
        self,
        audio: np.ndarray,
        sr: int,
        enhancement_type: str = "auto",
        aggressiveness: float = 0.5,
    ) -> np.ndarray:
        """
        Process audio with enhancement (noise reduction, de-essing, pitch correction, saturation).
        
        Args:
            audio: Input audio
            sr: Sample rate
            enhancement_type: "auto", "noise", "deess", "pitch", "saturation", or "all"
            aggressiveness: Enhancement strength (0.0-1.0)
            
        Returns:
            Enhanced audio
        """
        processed = audio.copy()
        
        if enhancement_type in ["auto", "all", "noise"]:
            processed = adaptive_noise_reduction(processed, sr)
        
        if enhancement_type in ["auto", "all", "deess"]:
            processed = adaptive_deess(processed, sr, aggressiveness=aggressiveness)
        
        if enhancement_type in ["auto", "all", "pitch"]:
            processed = correct_pitch(processed, sr, correction_strength=0.3 * aggressiveness)
        
        if enhancement_type in ["auto", "all", "saturation"]:
            processed = adaptive_saturation(processed, sr, amount=0.3 * aggressiveness)
        
        return processed.astype(np.float32)
    
    def process_by_genre_enhanced(
        self,
        audio: np.ndarray,
        sr: int,
        genre: str,
        aggressiveness: float = 0.6,
        target_lufs: Optional[float] = None,
        apply_restoration: bool = False,
        apply_enhancement: bool = False,
    ) -> np.ndarray:
        """
        Process audio with genre-specific chain and optional restoration/enhancement.
        
        Args:
            audio: Input audio
            sr: Sample rate
            genre: Genre name
            aggressiveness: Processing strength
            target_lufs: Target loudness
            apply_restoration: Apply restoration first
            apply_enhancement: Apply enhancement first
            
        Returns:
            Processed audio
        """
        processed = audio.copy()
        
        # Restoration
        if apply_restoration:
            processed = self.process_with_restoration(processed, sr)
        
        # Enhancement
        if apply_enhancement:
            processed = self.process_with_enhancement(processed, sr, aggressiveness=aggressiveness)
        
        # Genre-specific processing
        processed = process_by_genre(processed, sr, genre, aggressiveness=aggressiveness, target_lufs=target_lufs)
        
        return processed.astype(np.float32)
    
    def process_podcast(
        self,
        audio: np.ndarray,
        sr: int,
        clarity: float = 0.7,
        leveling: bool = True,
        gating: bool = True,
        target_lufs: float = -19.0,
    ) -> np.ndarray:
        """
        Process podcast/voice content.
        
        Args:
            audio: Input audio
            sr: Sample rate
            clarity: Clarity enhancement
            leveling: Enable leveling
            gating: Enable gating
            target_lufs: Target loudness
            
        Returns:
            Enhanced podcast audio
        """
        return enhance_podcast(
            audio, sr,
            clarity=clarity,
            leveling=leveling,
            gating=gating,
            target_lufs=target_lufs,
        )
    
    def analyze_comprehensive(
        self,
        audio: np.ndarray,
        sr: int,
    ) -> Dict[str, Any]:
        """
        Comprehensive analysis including metering, engagement, and quality.
        
        Args:
            audio: Input audio
            sr: Sample rate
            
        Returns:
            Comprehensive analysis results
        """
        analysis = {}
        
        # Metering
        analysis["metering"] = comprehensive_metering(audio, sr)
        
        # Engagement prediction
        try:
            engagement = self.engagement_predictor.predict(audio, sr)
            analysis["engagement"] = float(engagement)
        except Exception:
            analysis["engagement"] = 0.5  # Default
        
        # Quality metrics (from metering)
        analysis["quality"] = {
            "dynamic_range": analysis["metering"]["dynamic_range"]["dynamic_range_db"],
            "harmonic_ratio": analysis["metering"]["harmonics"]["harmonic_ratio"],
            "spectral_balance": analysis["metering"]["spectral_balance"],
        }
        
        return analysis
    
    def process_complete(
        self,
        audio: np.ndarray,
        sr: int,
        config: Dict[str, Any],
    ) -> tuple[np.ndarray, Dict[str, Any]]:
        """
        Complete processing pipeline with all features.
        
        Args:
            audio: Input audio
            sr: Sample rate
            config: Processing configuration
            
        Returns:
            (processed_audio, analysis_results)
        """
        processed = audio.copy()
        analysis = {}
        
        # Restoration
        if config.get("restore", False):
            processed = self.process_with_restoration(
                processed, sr,
                remove_noise=config.get("remove_noise", True),
                remove_clicks=config.get("remove_clicks", True),
                remove_hum=config.get("remove_hum", True),
            )
        
        # Enhancement
        if config.get("enhance", False):
            processed = self.process_with_enhancement(
                processed, sr,
                enhancement_type=config.get("enhancement_type", "auto"),
                aggressiveness=config.get("aggressiveness", 0.5),
            )
        
        # Genre-specific processing
        genre = config.get("genre")
        if genre:
            processed = self.process_by_genre_enhanced(
                processed, sr,
                genre=genre,
                aggressiveness=config.get("aggressiveness", 0.6),
                target_lufs=config.get("target_lufs"),
                apply_restoration=False,  # Already done
                apply_enhancement=False,  # Already done
            )
        
        # Podcast enhancement (if specified)
        if config.get("podcast", False):
            processed = self.process_podcast(
                processed, sr,
                clarity=config.get("clarity", 0.7),
                leveling=config.get("leveling", True),
                gating=config.get("gating", True),
                target_lufs=config.get("target_lufs", -19.0),
            )
        
        # Analysis
        if config.get("analyze", True):
            analysis = self.analyze_comprehensive(processed, sr)
        
        return processed.astype(np.float32), analysis


def process_file_advanced(
    input_path: str,
    output_path: str,
    config: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Process audio file with advanced pipeline.
    
    Args:
        input_path: Input file path
        output_path: Output file path
        config: Processing configuration
        
    Returns:
        Analysis results
    """
    # Load audio
    audio, sr = sf.read(input_path, dtype="float32")
    
    # Process
    pipeline = AdvancedPipeline()
    processed, analysis = pipeline.process_complete(audio, sr, config)
    
    # Save
    sf.write(output_path, processed, sr)
    
    return analysis

