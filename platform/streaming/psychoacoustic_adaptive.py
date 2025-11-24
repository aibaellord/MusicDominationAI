"""
Advanced Psychoacoustic Adaptation
Real-time adaptation using proven psychoacoustic models.
Personalized mix per listener archetype (learned from preferences).
"""

from __future__ import annotations

from typing import Dict, Optional

import numpy as np

from ai.psychoacoustic.resonance_mapper import apply_resonance_mapping, LISTENER_ARCHETYPES


class PsychoacousticAdaptive:
    """
    Advanced psychoacoustic adaptation for personalized playback.
    """
    
    def __init__(self):
        self.listener_preferences = {}
        self.archetype_map = LISTENER_ARCHETYPES
    
    def learn_listener_preferences(
        self,
        listener_id: str,
        preferred_settings: Dict,
        feedback: Dict,
    ):
        """
        Learn listener preferences from feedback.
        
        Args:
            listener_id: Listener identifier
            preferred_settings: Preferred processing settings
            feedback: Listener feedback
        """
        if listener_id not in self.listener_preferences:
            self.listener_preferences[listener_id] = {
                "settings": [],
                "feedback": [],
                "archetype": "professional",
            }
        
        self.listener_preferences[listener_id]["settings"].append(preferred_settings)
        self.listener_preferences[listener_id]["feedback"].append(feedback)
        
        # Update archetype based on preferences
        # (simplified - would use ML in production)
        if len(self.listener_preferences[listener_id]["settings"]) > 5:
            # Infer archetype from preferences
            avg_bass_boost = np.mean([
                s.get("bass_boost", 0.0)
                for s in self.listener_preferences[listener_id]["settings"]
            ])
            
            if avg_bass_boost > 3.0:
                self.listener_preferences[listener_id]["archetype"] = "bass_lover"
            elif avg_bass_boost < -1.0:
                self.listener_preferences[listener_id]["archetype"] = "clarity_seeker"
    
    def adapt_audio(
        self,
        audio: np.ndarray,
        sr: int,
        listener_id: Optional[str] = None,
        archetype: Optional[str] = None,
    ) -> np.ndarray:
        """
        Adapt audio for listener using psychoacoustic models.
        
        Args:
            audio: Input audio
            sr: Sample rate
            listener_id: Optional listener identifier
            archetype: Optional listener archetype
            
        Returns:
            Adapted audio
        """
        # Determine archetype
        if listener_id and listener_id in self.listener_preferences:
            archetype = self.listener_preferences[listener_id]["archetype"]
        elif archetype is None:
            archetype = "professional"
        
        # Apply resonance mapping
        adapted = apply_resonance_mapping(
            audio,
            sr,
            archetype=archetype,
            resonance_alignment_strength=0.7,
        )
        
        return adapted
    
    def get_optimal_settings(
        self,
        listener_id: Optional[str] = None,
        archetype: Optional[str] = None,
    ) -> Dict:
        """
        Get optimal settings for listener.
        
        Args:
            listener_id: Optional listener identifier
            archetype: Optional listener archetype
            
        Returns:
            Optimal settings dictionary
        """
        if listener_id and listener_id in self.listener_preferences:
            archetype = self.listener_preferences[listener_id]["archetype"]
        elif archetype is None:
            archetype = "professional"
        
        if archetype in self.archetype_map:
            config = self.archetype_map[archetype]
            return {
                "target_lufs": config.get("preferred_loudness", -14.0),
                "sweet_spots": config.get("sweet_spots", []),
                "sensitivity_curve": config.get("sensitivity_curve", "flat"),
            }
        
        return {}

