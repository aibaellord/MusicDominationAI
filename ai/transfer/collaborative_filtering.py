"""
Transfer Learning & Collaborative Filtering - Learn from Others
Learn from similar tracks and users for better starting points.
"""

from __future__ import annotations

from typing import List, Dict, Any, Optional, Tuple
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.decomposition import PCA
import torch
import torch.nn as nn


class TrackSimilarity:
    """Find similar tracks based on features"""
    
    def __init__(self, feature_dim: int = 128):
        self.feature_dim = feature_dim
        self.tracks: List[Dict[str, Any]] = []
        self.feature_matrix: Optional[np.ndarray] = None
    
    def add_track(self, track_id: str, features: Dict[str, Any], optimal_params: Dict[str, Any]):
        """Add track to database"""
        track = {
            'id': track_id,
            'features': features,
            'optimal_params': optimal_params,
        }
        self.tracks.append(track)
        self._update_feature_matrix()
    
    def _update_feature_matrix(self):
        """Update feature matrix for similarity computation"""
        if not self.tracks:
            return
        
        features_list = []
        for track in self.tracks:
            features = self._extract_features(track['features'])
            features_list.append(features)
        
        self.feature_matrix = np.array(features_list)
    
    def _extract_features(self, features: Dict[str, Any]) -> np.ndarray:
        """Extract feature vector"""
        vec = []
        vec.append(features.get('quality_score', 0.5))
        emotion = features.get('emotion_seed', [0.5, 0.5, 0.5, 0.5])
        if isinstance(emotion, list):
            vec.extend(emotion)
        else:
            vec.extend(emotion.flatten()[:4])
        
        # Pad to feature_dim
        vec_array = np.array(vec, dtype=np.float32)
        if len(vec_array) < self.feature_dim:
            vec_array = np.pad(vec_array, (0, self.feature_dim - len(vec_array)))
        else:
            vec_array = vec_array[:self.feature_dim]
        
        return vec_array
    
    def find_similar(
        self,
        query_features: Dict[str, Any],
        top_k: int = 5,
    ) -> List[Tuple[str, float, Dict[str, Any]]]:
        """
        Find similar tracks.
        
        Args:
            query_features: Query track features
            top_k: Number of similar tracks to return
            
        Returns:
            List of (track_id, similarity_score, optimal_params)
        """
        if not self.tracks or self.feature_matrix is None:
            return []
        
        # Extract query features
        query_vec = self._extract_features(query_features)
        query_vec = query_vec.reshape(1, -1)
        
        # Compute similarities
        similarities = cosine_similarity(query_vec, self.feature_matrix)[0]
        
        # Get top K
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        
        results = []
        for idx in top_indices:
            track = self.tracks[idx]
            results.append((
                track['id'],
                float(similarities[idx]),
                track['optimal_params'],
            ))
        
        return results


class UserSimilarity:
    """Find similar users based on preferences"""
    
    def __init__(self):
        self.users: Dict[str, Dict[str, Any]] = {}
        self.user_matrix: Optional[np.ndarray] = None
        self.user_ids: List[str] = []
    
    def add_user(self, user_id: str, preferences: Dict[str, Any]):
        """Add user preferences"""
        self.users[user_id] = preferences
        self._update_user_matrix()
    
    def _update_user_matrix(self):
        """Update user preference matrix"""
        if not self.users:
            return
        
        self.user_ids = list(self.users.keys())
        preferences_list = []
        
        for user_id in self.user_ids:
            prefs = self.users[user_id]
            pref_vec = self._extract_preferences(prefs)
            preferences_list.append(pref_vec)
        
        self.user_matrix = np.array(preferences_list)
    
    def _extract_preferences(self, preferences: Dict[str, Any]) -> np.ndarray:
        """Extract preference vector"""
        vec = [
            preferences.get('preferred_lufs', -14.0),
            preferences.get('preferred_comp_ratio', 2.0),
            preferences.get('preferred_reverb', 0.2),
            preferences.get('preferred_saturation', 0.3),
            preferences.get('preferred_genre_id', 0),
        ]
        return np.array(vec, dtype=np.float32)
    
    def find_similar_users(
        self,
        query_user_id: str,
        top_k: int = 5,
    ) -> List[Tuple[str, float]]:
        """
        Find similar users.
        
        Args:
            query_user_id: Query user ID
            top_k: Number of similar users
            
        Returns:
            List of (user_id, similarity_score)
        """
        if query_user_id not in self.users or self.user_matrix is None:
            return []
        
        query_idx = self.user_ids.index(query_user_id)
        query_vec = self.user_matrix[query_idx:query_idx+1]
        
        # Compute similarities
        similarities = cosine_similarity(query_vec, self.user_matrix)[0]
        
        # Get top K (excluding self)
        similarities[query_idx] = -1.0  # Exclude self
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        
        results = []
        for idx in top_indices:
            if similarities[idx] > 0:
                results.append((
                    self.user_ids[idx],
                    float(similarities[idx]),
                ))
        
        return results


class CollaborativeFiltering:
    """Collaborative filtering for recommendations"""
    
    def __init__(self):
        self.track_similarity = TrackSimilarity()
        self.user_similarity = UserSimilarity()
        self.user_track_ratings: Dict[Tuple[str, str], float] = {}  # (user_id, track_id) -> rating
    
    def add_rating(self, user_id: str, track_id: str, rating: float):
        """Add user rating for track"""
        self.user_track_ratings[(user_id, track_id)] = rating
    
    def recommend_tracks(
        self,
        user_id: str,
        top_k: int = 10,
    ) -> List[Tuple[str, float]]:
        """
        Recommend tracks for user.
        
        Args:
            user_id: User ID
            top_k: Number of recommendations
            
        Returns:
            List of (track_id, predicted_rating)
        """
        # Find similar users
        similar_users = self.user_similarity.find_similar_users(user_id, top_k=10)
        
        # Predict ratings based on similar users
        track_scores: Dict[str, float] = {}
        
        for similar_user_id, similarity in similar_users:
            # Get ratings from similar user
            for (uid, tid), rating in self.user_track_ratings.items():
                if uid == similar_user_id:
                    if tid not in track_scores:
                        track_scores[tid] = 0.0
                    track_scores[tid] += similarity * rating
        
        # Normalize and sort
        recommendations = sorted(
            track_scores.items(),
            key=lambda x: x[1],
            reverse=True
        )[:top_k]
        
        return recommendations
    
    def recommend_processing_params(
        self,
        track_features: Dict[str, Any],
        user_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Recommend processing parameters.
        
        Args:
            track_features: Track features
            user_id: Optional user ID for personalization
            
        Returns:
            Recommended processing parameters
        """
        # Find similar tracks
        similar_tracks = self.track_similarity.find_similar(track_features, top_k=3)
        
        if not similar_tracks:
            # Default parameters
            return {
                'mix_gain': 0.0,
                'comp_ratio': 2.0,
                'comp_threshold': -12.0,
            }
        
        # Weighted average of optimal parameters from similar tracks
        total_weight = sum(score for _, score, _ in similar_tracks)
        
        recommended = {}
        param_keys = ['mix_gain', 'comp_ratio', 'comp_threshold', 'reverb_wet']
        
        for key in param_keys:
            weighted_sum = sum(
                score * params.get(key, 0.0)
                for _, score, params in similar_tracks
            )
            recommended[key] = weighted_sum / (total_weight + 1e-10)
        
        # User personalization
        if user_id and user_id in self.user_similarity.users:
            user_prefs = self.user_similarity.users[user_id]
            # Blend with user preferences
            for key in param_keys:
                pref_key = f'preferred_{key}'
                if pref_key in user_prefs:
                    recommended[key] = 0.7 * recommended[key] + 0.3 * user_prefs[pref_key]
        
        return recommended


class TransferOptimizer:
    """Transfer learning for optimization"""
    
    def __init__(self, collaborative_filtering: CollaborativeFiltering):
        self.cf = collaborative_filtering
    
    def get_initial_config(
        self,
        track_features: Dict[str, Any],
        user_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Get initial configuration using transfer learning.
        
        Args:
            track_features: Track features
            user_id: Optional user ID
            
        Returns:
            Initial configuration for optimization
        """
        # Get recommended parameters from similar tracks/users
        recommended = self.cf.recommend_processing_params(track_features, user_id)
        
        # Add some exploration noise
        initial_config = {}
        for key, value in recommended.items():
            # Add small random perturbation for exploration
            noise = np.random.normal(0, 0.1 * abs(value))
            initial_config[key] = float(value + noise)
        
        return initial_config
    
    def transfer_learned_weights(
        self,
        source_model: nn.Module,
        target_model: nn.Module,
        freeze_layers: int = 0,
    ):
        """
        Transfer learned weights from source to target model.
        
        Args:
            source_model: Source model (trained on similar data)
            target_model: Target model (to be fine-tuned)
            freeze_layers: Number of layers to freeze
        """
        # Copy weights
        target_model.load_state_dict(source_model.state_dict(), strict=False)
        
        # Freeze early layers
        if freeze_layers > 0:
            layers = list(target_model.children())
            for i, layer in enumerate(layers[:freeze_layers]):
                for param in layer.parameters():
                    param.requires_grad = False

