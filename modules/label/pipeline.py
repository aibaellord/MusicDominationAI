"""
Label Stack - Complete Pipeline
End-to-end automation: discovery → scoring → mastering → marketing → dashboard.
"""

from __future__ import annotations

from typing import Dict, List, Optional

import numpy as np

from modules.label.discovery import TalentDiscovery
from modules.label.scoring import TalentScorer
from modules.label.auto_master import AutoMaster
from modules.label.marketing import create_marketing_package
from modules.label.dashboard import LabelDashboard


class LabelStackPipeline:
    """
    Complete automated label stack pipeline.
    """
    
    def __init__(self, opt_in: bool = True):
        self.discovery = TalentDiscovery(opt_in=opt_in)
        self.scorer = TalentScorer()
        self.auto_master = AutoMaster()
        self.dashboard = LabelDashboard()
    
    def run_pipeline(
        self,
        platforms: List[str] = ["soundcloud", "youtube"],
        min_hit_score: float = 0.6,
    ) -> List[Dict]:
        """
        Run complete pipeline.
        
        Args:
            platforms: Platforms to search
            min_hit_score: Minimum hit score threshold
            
        Returns:
            List of opportunities
        """
        opportunities = []
        
        # 1. Discovery
        for platform in platforms:
            artists = self.discovery.discover_from_platform(platform, limit=10)
            
            for artist in artists:
                # 2. Scoring (would need actual audio in production)
                # For now, use placeholder features
                audio_features = {
                    "lufs": -14.0,
                    "true_peak": -0.1,
                    "dynamic_range": 12.0,
                }
                emotion_features = {
                    "valence": 0.6,
                    "arousal": 0.7,
                    "tension": 0.5,
                }
                processing_features = {
                    "compression_ratio": 2.5,
                }
                
                score = self.scorer.score_artist(
                    artist,
                    audio_features,
                    emotion_features,
                    processing_features,
                )
                
                # Filter by minimum score
                if score["hit_score"] >= min_hit_score:
                    # 3. Auto-master (would need actual audio)
                    # Placeholder
                    mastered_audio = None  # Would load and master actual audio
                    
                    # 4. Marketing
                    marketing = create_marketing_package(
                        artist,
                        np.zeros(44100),  # Placeholder
                        44100,
                        emotion_features,
                        score["hit_score"],
                    )
                    
                    # 5. Add to dashboard
                    self.dashboard.add_opportunity(
                        artist,
                        score,
                        mastered_audio,
                        marketing,
                    )
                    
                    opportunities.append({
                        "artist": artist,
                        "score": score,
                        "marketing": marketing,
                    })
        
        return opportunities
    
    def get_dashboard_summary(self) -> Dict:
        """Get dashboard summary."""
        return {
            "pending": len(self.dashboard.get_pending_opportunities()),
            "accepted": len(self.dashboard.get_accepted_opportunities()),
            "rejected": len(self.dashboard.rejected),
            "total": len(self.dashboard.opportunities),
        }

