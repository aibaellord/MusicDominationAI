"""
TakeMaster360 Service
Unified service integrating all 30 TakeMaster360 modules
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple, Any
import numpy as np
import logging

from modules.takemaster360.ingest import AdvancedIngestSystem
from modules.takemaster360.repair import RNNoiseReducer, UNetDereverb, DeclipEngine
from modules.takemaster360.features import TransientMapper, YINPitchExtractor, ViterbiPitchSmoother
from modules.takemaster360.segmentation import PhraseSegmenter
from modules.takemaster360.classifier import EnhancedTakeClassifier
from modules.takemaster360.fusion import ViterbiFusionEngine
from modules.takemaster360.stitching import SpectralStitcher
from modules.takemaster360.morphing import MorphingEngine

logger = logging.getLogger(__name__)


class TakeMaster360:
    """
    Complete TakeMaster360 system integrating all 30 modules.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        
        # Initialize all modules
        self.ingest = AdvancedIngestSystem(default_sr=sr)
        self.noise_reducer = RNNoiseReducer()
        self.dereverb = UNetDereverb()
        self.declip = DeclipEngine()
        self.transient_mapper = TransientMapper()
        self.pitch_extractor = YINPitchExtractor()
        self.pitch_smoother = ViterbiPitchSmoother()
        self.phrase_segmenter = PhraseSegmenter()
        self.classifier = EnhancedTakeClassifier()
        self.fusion_engine = ViterbiFusionEngine()
        self.stitcher = SpectralStitcher()
        self.morpher = MorphingEngine()
        
        logger.info("TakeMaster360 initialized with all modules")
    
    def process_takes(
        self,
        take_files: List[str],
        mode: str = "expressive",
        target_emotion: Optional[np.ndarray] = None,
        repair: bool = True,
        phi_prior: float = 0.2,
        budget: int = 10,
    ) -> Tuple[np.ndarray, Dict[str, Any]]:
        """
        Process multiple takes through complete TakeMaster360 pipeline.
        
        Args:
            take_files: List of take file paths
            mode: Comping mode ("natural", "tight", "expressive")
            target_emotion: Target emotion vector
            repair: Apply repair (denoise, declip, dereverb)
            phi_prior: Golden ratio prior strength
            budget: Processing budget (iterations)
            
        Returns:
            (comped_audio, metadata)
        """
        logger.info(f"Processing {len(take_files)} takes in {mode} mode")
        
        # Step 1: Ingest takes
        takes = {}
        for file_path in take_files:
            try:
                take_data = self.ingest.ingest_file(file_path, target_sr=self.sr)
                takes[file_path] = take_data['audio']
            except Exception as e:
                logger.error(f"Failed to ingest {file_path}: {e}")
                continue
        
        if len(takes) == 0:
            raise ValueError("No valid takes to process")
        
        # Step 2: Repair takes
        if repair:
            takes = self._repair_takes(takes)
        
        # Step 3: Extract features
        take_features = {}
        take_quality = {}
        take_emotions = {}
        
        for take_id, audio in takes.items():
            # Extract features
            features = self._extract_all_features(audio)
            take_features[take_id] = features
            
            # Classify
            classification = self.classifier.classify_take(audio, self.sr, features)
            take_quality[take_id] = classification['quality_score']
            take_emotions[take_id] = classification['emotion_seed']
        
        # Step 4: Fuse takes
        path, fusion_metadata = self.fusion_engine.fuse_takes(
            take_features,
            take_quality,
            take_emotions,
            target_emotion,
        )
        
        # Step 5: Stitch audio
        comped_audio = self._stitch_from_path(takes, path, fusion_metadata['take_ids'])
        
        # Step 6: Generate variants if requested
        if mode in ["natural", "tight", "expressive"]:
            comped_audio = self._apply_mode(comped_audio, mode)
        
        metadata = {
            'takes_processed': len(takes),
            'mode': mode,
            'fusion_path': path.tolist(),
            'take_quality': take_quality,
            'take_emotions': {k: v.tolist() if isinstance(v, np.ndarray) else v 
                            for k, v in take_emotions.items()},
            'fusion_metadata': fusion_metadata,
        }
        
        logger.info("TakeMaster360 processing complete")
        return comped_audio, metadata
    
    def _repair_takes(self, takes: Dict[str, np.ndarray]) -> Dict[str, np.ndarray]:
        """Repair all takes"""
        repaired = {}
        for take_id, audio in takes.items():
            # Denoise
            audio = self.noise_reducer.reduce_noise(audio, self.sr)
            # Dereverb
            audio = self.dereverb.dereverb(audio, self.sr)
            # Declip
            audio = self.declip.declip(audio, self.sr)
            repaired[take_id] = audio
        return repaired
    
    def _extract_all_features(
        self,
        audio: np.ndarray,
    ) -> Dict[str, np.ndarray]:
        """Extract all features for a take"""
        features = {}
        
        # Transients
        transient_times, transient_strengths = self.transient_mapper.map_transients(audio, self.sr)
        features['transient_times'] = transient_times
        features['transient_strengths'] = transient_strengths
        
        # Pitch
        pitch_times, pitch_values = self.pitch_extractor.extract_pitch(audio, self.sr)
        pitch_smooth = self.pitch_smoother.smooth_pitch(pitch_values, pitch_times)
        features['f0'] = pitch_smooth
        features['f0_times'] = pitch_times
        
        # RMS
        import librosa
        rms = librosa.feature.rms(y=audio, hop_length=512)[0]
        features['rms'] = rms
        
        # Spectral centroid
        spectral_centroid = librosa.feature.spectral_centroid(y=audio, sr=self.sr, hop_length=512)[0]
        features['spectral_centroid'] = spectral_centroid
        
        # Mel spectrogram
        mel = librosa.feature.melspectrogram(y=audio, sr=self.sr, n_mels=128)
        features['mel'] = mel
        
        return features
    
    def _stitch_from_path(
        self,
        takes: Dict[str, np.ndarray],
        path: np.ndarray,
        take_ids: List[str],
    ) -> np.ndarray:
        """Stitch audio from Viterbi path"""
        # Group path into segments
        segments = []
        current_take_idx = path[0]
        segment_start = 0
        
        hop_length = 512
        for t, take_idx in enumerate(path):
            if take_idx != current_take_idx:
                # End of segment
                take_id = take_ids[current_take_idx]
                segment_end = t * hop_length
                segment = takes[take_id][segment_start:segment_end]
                segments.append(segment)
                
                # Start new segment
                current_take_idx = take_idx
                segment_start = segment_end
        
        # Add final segment
        take_id = take_ids[current_take_idx]
        segment = takes[take_id][segment_start:]
        segments.append(segment)
        
        # Stitch segments
        comped = self.stitcher.stitch_audio(segments, self.sr)
        
        return comped
    
    def _apply_mode(
        self,
        audio: np.ndarray,
        mode: str,
    ) -> np.ndarray:
        """Apply mode-specific processing"""
        if mode == "tight":
            # Tighter timing
            # Could apply time-stretching here
            pass
        elif mode == "expressive":
            # More expressive
            # Could apply dynamics processing
            pass
        # "natural" mode: no additional processing
        
        return audio







