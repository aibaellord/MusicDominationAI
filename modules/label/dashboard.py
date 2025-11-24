"""
Label Stack - Dashboard
Creator accept/reject dashboard for discovered opportunities.
"""

from __future__ import annotations

from typing import Dict, List, Optional

import json
import os


class LabelDashboard:
    """
    Dashboard for label stack operations.
    """
    
    def __init__(self, dashboard_path: str = "data/label_dashboard.json"):
        self.dashboard_path = dashboard_path
        self.opportunities = []
        self.accepted = []
        self.rejected = []
    
    def add_opportunity(
        self,
        artist: Dict,
        score: Dict,
        mastered_audio: Optional[np.ndarray] = None,
        marketing: Optional[Dict] = None,
    ):
        """
        Add discovered opportunity to dashboard.
        
        Args:
            artist: Artist information
            score: A&R score
            mastered_audio: Optional mastered audio
            marketing: Optional marketing package
        """
        opportunity = {
            "opportunity_id": f"opp_{len(self.opportunities)}",
            "artist": artist,
            "score": score,
            "mastered_audio_path": None,  # Would save audio and store path
            "marketing": marketing,
            "status": "pending",
            "timestamp": None,  # Would add timestamp
        }
        
        self.opportunities.append(opportunity)
        self.save()
    
    def accept_opportunity(self, opportunity_id: str):
        """Accept opportunity."""
        for opp in self.opportunities:
            if opp["opportunity_id"] == opportunity_id:
                opp["status"] = "accepted"
                self.accepted.append(opp)
                self.save()
                return True
        return False
    
    def reject_opportunity(self, opportunity_id: str):
        """Reject opportunity."""
        for opp in self.opportunities:
            if opp["opportunity_id"] == opportunity_id:
                opp["status"] = "rejected"
                self.rejected.append(opp)
                self.save()
                return True
        return False
    
    def get_pending_opportunities(self) -> List[Dict]:
        """Get pending opportunities."""
        return [opp for opp in self.opportunities if opp["status"] == "pending"]
    
    def get_accepted_opportunities(self) -> List[Dict]:
        """Get accepted opportunities."""
        return self.accepted
    
    def save(self):
        """Save dashboard state."""
        os.makedirs(os.path.dirname(self.dashboard_path), exist_ok=True)
        data = {
            "opportunities": self.opportunities,
            "accepted": self.accepted,
            "rejected": self.rejected,
        }
        with open(self.dashboard_path, 'w') as f:
            json.dump(data, f, indent=2)
    
    def load(self):
        """Load dashboard state."""
        if os.path.exists(self.dashboard_path):
            with open(self.dashboard_path, 'r') as f:
                data = json.load(f)
                self.opportunities = data.get("opportunities", [])
                self.accepted = data.get("accepted", [])
                self.rejected = data.get("rejected", [])

