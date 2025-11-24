"""
Label Stack - Auto Master
Aurora renders demo for discovered talent.
"""

from __future__ import annotations

from typing import Dict, Optional

import numpy as np

from modules.mastersmith.service import MasterSmith


class AutoMaster:
    """
    Automatic mastering for discovered talent.
    """
    
    def __init__(self):
        self.master_smith = MasterSmith()
    
    def master_demo(
        self,
        audio: np.ndarray,
        sr: int,
        artist_id: str,
        target_profile: str = "spotify",
    ) -> np.ndarray:
        """
        Master demo audio for artist.
        
        Args:
            audio: Input audio
            sr: Sample rate
            artist_id: Artist identifier
            target_profile: Target device profile
            
        Returns:
            Mastered audio
        """
        # Use MasterSmith to master
        mastered = self.master_smith.master(
            audio,
            sr,
            target_lufs=-14.0,
            device_profile=target_profile,
        )
        
        return mastered
    
    def generate_demo_metadata(
        self,
        artist: Dict,
        mastered_audio: np.ndarray,
        sr: int,
    ) -> Dict:
        """
        Generate metadata for mastered demo.
        
        Args:
            artist: Artist information
            mastered_audio: Mastered audio
            sr: Sample rate
            
        Returns:
            Metadata dictionary
        """
        # Extract features
        from ai.feature_extraction import extract_features
        features = extract_features(mastered_audio, sr)
        
        return {
            "artist_id": artist.get("artist_id"),
            "artist_name": artist.get("name"),
            "duration": len(mastered_audio) / sr,
            "sample_rate": sr,
            "features": features,
            "mastered_date": None,  # Would add timestamp
        }

