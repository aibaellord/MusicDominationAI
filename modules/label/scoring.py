"""
Label Stack - Scoring
A&R oracle rates discovered talent.
"""

from __future__ import annotations

from typing import Dict, List

from ai.market.oracle import AROracle


class TalentScorer:
    """
    Scores discovered talent using A&R oracle.
    """
    
    def __init__(self):
        self.oracle = AROracle()
    
    def score_artist(
        self,
        artist: Dict,
        audio_features: Dict,
        emotion_features: Dict,
        processing_features: Dict,
    ) -> Dict:
        """
        Score artist using A&R oracle.
        
        Args:
            artist: Artist information
            audio_features: Audio features
            emotion_features: Emotion features
            processing_features: Processing features
            
        Returns:
            Score dictionary
        """
        hit_score, reasons = self.oracle.predict(
            audio_features,
            emotion_features,
            processing_features,
        )
        
        return {
            "artist_id": artist.get("artist_id"),
            "hit_score": hit_score,
            "reasons": reasons,
            "recommendation": "sign" if hit_score > 0.7 else "consider" if hit_score > 0.5 else "pass",
        }
    
    def score_batch(
        self,
        artists: List[Dict],
        features_list: List[Dict],
    ) -> List[Dict]:
        """
        Score multiple artists.
        
        Args:
            artists: List of artists
            features_list: List of feature dictionaries
            
        Returns:
            List of scores
        """
        scores = []
        for artist, features in zip(artists, features_list):
            score = self.score_artist(
                artist,
                features.get("audio", {}),
                features.get("emotion", {}),
                features.get("processing", {}),
            )
            scores.append(score)
        
        # Sort by hit score
        scores.sort(key=lambda x: x["hit_score"], reverse=True)
        
        return scores

