"""
User Preference Learning
Learns user preferences and adapts processing accordingly.
Personalized maximum quality processing.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple
import numpy as np
from collections import defaultdict
import json
from pathlib import Path


class UserPreferenceLearner:
    """
    Learns user preferences from feedback and adapts processing.
    """
    
    def __init__(self, user_id: Optional[str] = None):
        self.user_id = user_id
        self.preferences = {
            "preferred_modes": defaultdict(int),
            "preferred_phases": defaultdict(int),
            "quality_targets": {},
            "processing_speed_preference": "balanced",
            "quality_vs_speed": 0.7,  # 0 = speed, 1 = quality
        }
        self.feedback_history = []
        self.learning_rate = 0.1
    
    def record_feedback(
        self,
        processing_result: Dict,
        user_rating: float,
        user_comments: Optional[str] = None,
    ):
        """
        Record user feedback.
        
        Args:
            processing_result: Result from processing
            user_rating: User rating (0-10)
            user_comments: Optional user comments
        """
        feedback = {
            "timestamp": np.datetime64('now'),
            "processing_result": processing_result,
            "user_rating": user_rating,
            "user_comments": user_comments,
            "mode": processing_result.get("mode", "unknown"),
            "phases_applied": list(processing_result.get("phases", {}).keys()),
        }
        
        self.feedback_history.append(feedback)
        
        # Update preferences based on feedback
        self._update_preferences(feedback)
    
    def _update_preferences(self, feedback: Dict):
        """Update preferences based on feedback."""
        rating = feedback["user_rating"]
        mode = feedback["mode"]
        phases = feedback["phases_applied"]
        
        # Update mode preference
        if rating >= 8.0:  # High rating
            self.preferences["preferred_modes"][mode] += 1
        elif rating <= 5.0:  # Low rating
            self.preferences["preferred_modes"][mode] -= 1
        
        # Update phase preferences
        if rating >= 8.0:
            for phase in phases:
                self.preferences["preferred_phases"][phase] += 1
        
        # Update quality vs speed preference
        if rating >= 8.0 and mode == "maximum":
            self.preferences["quality_vs_speed"] = min(1.0, self.preferences["quality_vs_speed"] + self.learning_rate)
        elif rating >= 8.0 and mode == "fast":
            self.preferences["quality_vs_speed"] = max(0.0, self.preferences["quality_vs_speed"] - self.learning_rate)
    
    def get_personalized_config(self) -> Dict:
        """
        Get personalized configuration based on learned preferences.
        
        Returns:
            Personalized configuration
        """
        # Determine preferred mode
        if self.preferences["preferred_modes"]:
            preferred_mode = max(
                self.preferences["preferred_modes"].items(),
                key=lambda x: x[1]
            )[0]
        else:
            # Default based on quality vs speed preference
            if self.preferences["quality_vs_speed"] >= 0.7:
                preferred_mode = "maximum"
            elif self.preferences["quality_vs_speed"] >= 0.4:
                preferred_mode = "balanced"
            else:
                preferred_mode = "fast"
        
        # Determine which phases to enable
        enabled_phases = {}
        if self.preferences["preferred_phases"]:
            # Enable phases with positive preference
            for phase, preference in self.preferences["preferred_phases"].items():
                enabled_phases[phase] = preference > 0
        else:
            # Default: enable all
            enabled_phases = {
                "phase1": True,
                "phase2": True,
                "phase3": True,
                "phase4": True,
                "phase5": True,
                "phase6": True,
                "phase7": True,
            }
        
        return {
            "mode": preferred_mode,
            "enabled_phases": enabled_phases,
            "quality_vs_speed": self.preferences["quality_vs_speed"],
            "quality_targets": self.preferences.get("quality_targets", {}),
        }
    
    def save_preferences(self, filepath: str):
        """Save preferences to file."""
        data = {
            "user_id": self.user_id,
            "preferences": self.preferences,
            "feedback_count": len(self.feedback_history),
        }
        
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2, default=str)
    
    def load_preferences(self, filepath: str):
        """Load preferences from file."""
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        self.user_id = data.get("user_id")
        self.preferences = data.get("preferences", self.preferences)








