"""
Adaptive Learning System
Learns from user preferences and feedback to improve processing.
"""

from __future__ import annotations

from typing import Dict, Any, List, Optional
import numpy as np
import json
import os
from datetime import datetime
from collections import defaultdict
import logging

from ai.utils import get_cache_dir

logger = logging.getLogger(__name__)


class UserPreferenceLearner:
    """
    Learns user preferences from feedback and adjusts processing accordingly.
    """
    
    def __init__(self, user_id: Optional[str] = None):
        self.user_id = user_id or "default"
        self.preferences_file = os.path.join(
            get_cache_dir(),
            "user_preferences",
            f"{self.user_id}_preferences.json"
        )
        os.makedirs(os.path.dirname(self.preferences_file), exist_ok=True)
        self.preferences = self._load_preferences()
    
    def _load_preferences(self) -> Dict[str, Any]:
        """Load user preferences from disk"""
        if os.path.exists(self.preferences_file):
            try:
                with open(self.preferences_file, "r") as f:
                    return json.load(f)
            except Exception as e:
                logger.warning(f"Error loading preferences: {e}")
        return {
            "preferred_lufs": -14.0,
            "preferred_compression": 2.5,
            "preferred_device": "spotify",
            "emotion_preferences": [0.5, 0.5, 0.5, 0.5],
            "feedback_history": [],
            "adjustment_weights": {},
        }
    
    def _save_preferences(self):
        """Save preferences to disk"""
        try:
            with open(self.preferences_file, "w") as f:
                json.dump(self.preferences, f, indent=2)
        except Exception as e:
            logger.error(f"Error saving preferences: {e}")
    
    def record_feedback(
        self,
        job_id: str,
        rating: float,
        config: Dict[str, Any],
        metadata: Optional[Dict[str, Any]] = None,
    ):
        """
        Record user feedback on a processing result.
        
        Args:
            job_id: Job identifier
            rating: User rating (0.0-1.0 or -1.0 to 1.0)
            config: Processing configuration used
            metadata: Additional metadata
        """
        feedback = {
            "job_id": job_id,
            "rating": float(rating),
            "config": config,
            "metadata": metadata or {},
            "timestamp": datetime.now().isoformat(),
        }
        
        self.preferences["feedback_history"].append(feedback)
        
        # Keep only last 1000 feedback entries
        if len(self.preferences["feedback_history"]) > 1000:
            self.preferences["feedback_history"] = self.preferences["feedback_history"][-1000:]
        
        # Update preferences based on feedback
        self._update_preferences_from_feedback(feedback)
        self._save_preferences()
    
    def _update_preferences_from_feedback(self, feedback: Dict[str, Any]):
        """Update preferences based on feedback"""
        rating = feedback["rating"]
        config = feedback["config"]
        
        # Weighted moving average of preferred settings
        alpha = 0.1  # Learning rate
        
        if rating > 0.5:  # Positive feedback
            # Update preferred LUFS
            if "target_lufs" in config:
                current = self.preferences.get("preferred_lufs", -14.0)
                self.preferences["preferred_lufs"] = (
                    (1 - alpha) * current + alpha * config["target_lufs"]
                )
            
            # Update preferred compression
            if "comp_ratio" in config:
                current = self.preferences.get("preferred_compression", 2.5)
                self.preferences["preferred_compression"] = (
                    (1 - alpha) * current + alpha * config["comp_ratio"]
                )
            
            # Update emotion preferences
            if "target_emotion" in config:
                current = np.array(self.preferences.get("emotion_preferences", [0.5, 0.5, 0.5, 0.5]))
                target = np.array(config["target_emotion"])
                self.preferences["emotion_preferences"] = (
                    (1 - alpha) * current + alpha * target
                ).tolist()
    
    def get_preferred_config(self, base_config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Adjust configuration based on learned preferences.
        
        Args:
            base_config: Base configuration
            
        Returns:
            Adjusted configuration
        """
        adjusted = base_config.copy()
        
        # Adjust LUFS target
        if "target_lufs" not in adjusted:
            adjusted["target_lufs"] = self.preferences.get("preferred_lufs", -14.0)
        else:
            # Blend with preference
            preferred = self.preferences.get("preferred_lufs", -14.0)
            adjusted["target_lufs"] = 0.7 * adjusted["target_lufs"] + 0.3 * preferred
        
        # Adjust compression
        if "comp_ratio" in adjusted:
            preferred = self.preferences.get("preferred_compression", 2.5)
            adjusted["comp_ratio"] = 0.7 * adjusted["comp_ratio"] + 0.3 * preferred
        
        # Adjust emotion target
        if "target_emotion" in adjusted:
            preferred = np.array(self.preferences.get("emotion_preferences", [0.5, 0.5, 0.5, 0.5]))
            target = np.array(adjusted["target_emotion"])
            adjusted["target_emotion"] = (0.7 * target + 0.3 * preferred).tolist()
        
        return adjusted
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get learning statistics"""
        history = self.preferences.get("feedback_history", [])
        if not history:
            return {"total_feedback": 0}
        
        ratings = [f["rating"] for f in history]
        return {
            "total_feedback": len(history),
            "average_rating": float(np.mean(ratings)),
            "positive_feedback_ratio": float(np.mean([r > 0.5 for r in ratings])),
            "preferred_lufs": self.preferences.get("preferred_lufs", -14.0),
            "preferred_compression": self.preferences.get("preferred_compression", 2.5),
        }


class GlobalLearningSystem:
    """
    Global learning system that aggregates preferences across all users.
    """
    
    def __init__(self):
        self.global_preferences_file = os.path.join(get_cache_dir(), "global_preferences.json")
        self.global_preferences = self._load_global_preferences()
    
    def _load_global_preferences(self) -> Dict[str, Any]:
        """Load global preferences"""
        if os.path.exists(self.global_preferences_file):
            try:
                with open(self.global_preferences_file, "r") as f:
                    return json.load(f)
            except Exception:
                pass
        return {
            "genre_preferences": {},
            "device_preferences": {},
            "common_configs": [],
        }
    
    def aggregate_feedback(self, user_feedback: List[Dict[str, Any]]):
        """Aggregate feedback from multiple users"""
        # Update genre preferences
        genre_stats = defaultdict(lambda: {"count": 0, "avg_rating": 0.0})
        
        for feedback in user_feedback:
            metadata = feedback.get("metadata", {})
            genre = metadata.get("genre", "unknown")
            rating = feedback.get("rating", 0.5)
            
            stats = genre_stats[genre]
            stats["count"] += 1
            stats["avg_rating"] = (
                (stats["avg_rating"] * (stats["count"] - 1) + rating) / stats["count"]
            )
        
        self.global_preferences["genre_preferences"] = dict(genre_stats)
        
        # Save
        with open(self.global_preferences_file, "w") as f:
            json.dump(self.global_preferences, f, indent=2)

