"""
User Feedback System
Collects and manages user feedback.
"""

import json
from typing import Dict, List, Optional
from datetime import datetime
from pathlib import Path


class UserFeedbackSystem:
    """System for collecting user feedback."""
    
    def __init__(self, feedback_file: Optional[str] = None):
        self.feedback_file = feedback_file or "user_feedback.json"
        self.feedback = self._load_feedback()
    
    def _load_feedback(self) -> List[Dict]:
        """Load existing feedback."""
        if Path(self.feedback_file).exists():
            with open(self.feedback_file, 'r') as f:
                return json.load(f)
        return []
    
    def _save_feedback(self):
        """Save feedback to file."""
        with open(self.feedback_file, 'w') as f:
            json.dump(self.feedback, f, indent=2)
    
    def submit_feedback(
        self,
        user_id: str,
        rating: int,  # 1-5
        comments: str,
        feature: Optional[str] = None
    ):
        """
        Submit user feedback.
        
        Args:
            user_id: User identifier
            rating: Rating (1-5)
            comments: Feedback comments
            feature: Feature being rated (optional)
        """
        feedback = {
            "user_id": user_id,
            "rating": rating,
            "comments": comments,
            "feature": feature,
            "timestamp": datetime.now().isoformat()
        }
        
        self.feedback.append(feedback)
        self._save_feedback()
    
    def get_average_rating(self) -> float:
        """Get average rating."""
        if not self.feedback:
            return 0.0
        
        ratings = [f["rating"] for f in self.feedback]
        return sum(ratings) / len(ratings)


# Global feedback system
_feedback_system = None


def get_feedback_system() -> UserFeedbackSystem:
    """Get global feedback system instance."""
    global _feedback_system
    if _feedback_system is None:
        _feedback_system = UserFeedbackSystem()
    return _feedback_system

