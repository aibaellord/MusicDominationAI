"""
Collective Neural Intelligence
Learn from thousands of listeners' brain responses.

Builds universal and personalized models from collective neural data.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
from collections import defaultdict
import logging

from .eeg_interface import BrainWaveState
from .brain_response_analyzer import EmotionalState

logger = logging.getLogger(__name__)


@dataclass
class NeuralPattern:
    """A discovered neural pattern."""
    pattern_id: str
    audio_features: Dict[str, float]
    brain_response: Dict[str, float]
    emotion_triggered: str
    frequency: int  # How often this pattern occurs
    confidence: float


@dataclass
class ListenerProfile:
    """Profile of a listener's neural responses."""
    listener_id: str
    responses: List[Dict[str, Any]]
    preferences: Dict[str, float]
    sensitivity: Dict[str, float]  # How sensitive to different features
    baseline_brain_state: Optional[BrainWaveState] = None


class NeuralPatternDatabase:
    """
    Database of neural patterns from collective responses.
    """
    
    def __init__(self):
        """Initialize neural pattern database."""
        self.patterns: List[NeuralPattern] = []
        self.pattern_index: Dict[str, List[NeuralPattern]] = defaultdict(list)
        self.listener_profiles: Dict[str, ListenerProfile] = {}
        
        logger.info("NeuralPatternDatabase initialized")
    
    def add_pattern(self, pattern: NeuralPattern):
        """Add a pattern to the database."""
        self.patterns.append(pattern)
        self.pattern_index[pattern.emotion_triggered].append(pattern)
    
    def find_patterns_for_emotion(
        self,
        emotion: str,
        min_confidence: float = 0.5,
    ) -> List[NeuralPattern]:
        """Find patterns that trigger a specific emotion."""
        patterns = self.pattern_index.get(emotion, [])
        return [p for p in patterns if p.confidence >= min_confidence]
    
    def find_similar_patterns(
        self,
        audio_features: Dict[str, float],
        top_k: int = 5,
    ) -> List[NeuralPattern]:
        """Find patterns with similar audio features."""
        if not self.patterns:
            return []
        
        # Calculate similarity for each pattern
        similarities = []
        for pattern in self.patterns:
            similarity = self._calculate_feature_similarity(
                audio_features, pattern.audio_features
            )
            similarities.append((pattern, similarity))
        
        # Sort by similarity
        similarities.sort(key=lambda x: x[1], reverse=True)
        
        return [p for p, _ in similarities[:top_k]]
    
    def _calculate_feature_similarity(
        self,
        features1: Dict[str, float],
        features2: Dict[str, float],
    ) -> float:
        """Calculate similarity between two feature sets."""
        common_keys = set(features1.keys()) & set(features2.keys())
        if not common_keys:
            return 0.0
        
        total_diff = 0.0
        for key in common_keys:
            total_diff += (features1[key] - features2[key]) ** 2
        
        # Normalize: 1.0 = identical, 0.0 = very different
        return 1.0 / (1.0 + np.sqrt(total_diff / len(common_keys)))
    
    def add_listener_profile(self, profile: ListenerProfile):
        """Add a listener profile."""
        self.listener_profiles[profile.listener_id] = profile
    
    def get_listener_profile(self, listener_id: str) -> Optional[ListenerProfile]:
        """Get a listener profile."""
        return self.listener_profiles.get(listener_id)


class CollectiveNeuralIntelligence:
    """
    Learn from thousands of listeners' brain responses.
    
    Capabilities:
    - Find universal patterns
    - Identify individual differences
    - Create personalized models
    - Predict brain response for new listeners
    """
    
    def __init__(self):
        """Initialize collective neural intelligence."""
        self.database = NeuralPatternDatabase()
        self.universal_patterns: List[NeuralPattern] = []
        self.personalized_models: Dict[str, Dict[str, Any]] = {}
        self.pattern_counter = 0
        
        logger.info("CollectiveNeuralIntelligence initialized")
    
    def learn_from_response(
        self,
        audio_features: Dict[str, float],
        brain_response: BrainWaveState,
        emotion: str,
        listener_id: str = "anonymous",
    ):
        """
        Learn from a single listener response.
        
        Args:
            audio_features: Features of the audio
            brain_response: Brain wave response
            emotion: Emotion triggered
            listener_id: Listener identifier
        """
        self.pattern_counter += 1
        
        # Create pattern
        pattern = NeuralPattern(
            pattern_id=f"pattern_{self.pattern_counter}",
            audio_features=audio_features,
            brain_response=brain_response.normalized(),
            emotion_triggered=emotion,
            frequency=1,
            confidence=0.5,  # Initial confidence
        )
        
        # Check for similar existing patterns
        similar = self.database.find_similar_patterns(audio_features, top_k=1)
        if similar and self._patterns_match(pattern, similar[0]):
            # Update existing pattern
            similar[0].frequency += 1
            similar[0].confidence = min(1.0, similar[0].confidence + 0.1)
        else:
            # Add new pattern
            self.database.add_pattern(pattern)
        
        # Update listener profile
        self._update_listener_profile(listener_id, audio_features, brain_response, emotion)
    
    def learn_from_collective(
        self,
        audio_samples: List[np.ndarray],
        brain_responses: List[BrainWaveState],
        emotions: List[str],
        listener_ids: List[str],
    ):
        """
        Learn from collective responses.
        
        Args:
            audio_samples: List of audio samples
            brain_responses: List of brain responses
            emotions: List of emotions triggered
            listener_ids: List of listener IDs
        """
        logger.info(f"Learning from {len(audio_samples)} collective responses")
        
        for audio, response, emotion, listener_id in zip(
            audio_samples, brain_responses, emotions, listener_ids
        ):
            # Extract features (simplified)
            features = self._extract_features(audio)
            self.learn_from_response(features, response, emotion, listener_id)
        
        # Find universal patterns
        self._discover_universal_patterns()
        
        # Build personalized models
        self._build_personalized_models()
        
        logger.info(f"Learned {len(self.universal_patterns)} universal patterns")
    
    def predict_brain_response(
        self,
        audio_features: Dict[str, float],
        listener_id: Optional[str] = None,
    ) -> Dict[str, float]:
        """
        Predict brain response for audio.
        
        Args:
            audio_features: Audio features
            listener_id: Optional listener ID for personalization
            
        Returns:
            Predicted brain response
        """
        # Find similar patterns
        similar_patterns = self.database.find_similar_patterns(audio_features, top_k=10)
        
        if not similar_patterns:
            # Return baseline prediction
            return {
                'alpha': 0.3, 'beta': 0.3, 'theta': 0.2,
                'delta': 0.1, 'gamma': 0.1,
            }
        
        # Weighted average of similar patterns
        prediction = defaultdict(float)
        total_weight = 0.0
        
        for pattern in similar_patterns:
            weight = pattern.confidence * pattern.frequency
            for key, value in pattern.brain_response.items():
                prediction[key] += value * weight
            total_weight += weight
        
        if total_weight > 0:
            prediction = {k: v / total_weight for k, v in prediction.items()}
        
        # Personalize if listener known
        if listener_id and listener_id in self.personalized_models:
            model = self.personalized_models[listener_id]
            prediction = self._apply_personalization(prediction, model)
        
        return dict(prediction)
    
    def predict_emotion(
        self,
        audio_features: Dict[str, float],
        listener_id: Optional[str] = None,
    ) -> Tuple[str, float]:
        """
        Predict emotion triggered by audio.
        
        Returns:
            (emotion_name, confidence)
        """
        similar_patterns = self.database.find_similar_patterns(audio_features, top_k=10)
        
        if not similar_patterns:
            return ('neutral', 0.5)
        
        # Vote by emotion
        emotion_votes: Dict[str, float] = defaultdict(float)
        for pattern in similar_patterns:
            emotion_votes[pattern.emotion_triggered] += pattern.confidence
        
        # Find winner
        best_emotion = max(emotion_votes, key=emotion_votes.get)
        confidence = emotion_votes[best_emotion] / sum(emotion_votes.values())
        
        return (best_emotion, confidence)
    
    def get_audio_recommendations(
        self,
        target_emotion: str,
        listener_id: Optional[str] = None,
    ) -> Dict[str, float]:
        """
        Get audio feature recommendations for target emotion.
        
        Returns:
            Recommended audio features
        """
        patterns = self.database.find_patterns_for_emotion(target_emotion)
        
        if not patterns:
            return {}
        
        # Average features of successful patterns
        recommendations = defaultdict(float)
        for pattern in patterns:
            for key, value in pattern.audio_features.items():
                recommendations[key] += value
        
        recommendations = {k: v / len(patterns) for k, v in recommendations.items()}
        
        return dict(recommendations)
    
    def _extract_features(self, audio: np.ndarray) -> Dict[str, float]:
        """Extract features from audio (simplified)."""
        features = {}
        
        features['rms'] = np.sqrt(np.mean(audio ** 2))
        features['peak'] = np.max(np.abs(audio))
        features['zcr'] = np.sum(np.abs(np.diff(np.sign(audio)))) / (2 * len(audio))
        
        return features
    
    def _patterns_match(self, p1: NeuralPattern, p2: NeuralPattern) -> bool:
        """Check if two patterns are essentially the same."""
        if p1.emotion_triggered != p2.emotion_triggered:
            return False
        
        similarity = self.database._calculate_feature_similarity(
            p1.audio_features, p2.audio_features
        )
        return similarity > 0.9
    
    def _update_listener_profile(
        self,
        listener_id: str,
        features: Dict[str, float],
        response: BrainWaveState,
        emotion: str,
    ):
        """Update listener profile with new response."""
        profile = self.database.get_listener_profile(listener_id)
        
        if profile is None:
            profile = ListenerProfile(
                listener_id=listener_id,
                responses=[],
                preferences={},
                sensitivity={},
            )
            self.database.add_listener_profile(profile)
        
        profile.responses.append({
            'features': features,
            'response': response.normalized(),
            'emotion': emotion,
        })
        
        # Update preferences (emotions triggered more often)
        if emotion in profile.preferences:
            profile.preferences[emotion] += 0.1
        else:
            profile.preferences[emotion] = 0.1
    
    def _discover_universal_patterns(self):
        """Discover universal patterns across all listeners."""
        # Find patterns that occur frequently with high confidence
        self.universal_patterns = [
            p for p in self.database.patterns
            if p.frequency >= 3 and p.confidence >= 0.7
        ]
        
        logger.info(f"Discovered {len(self.universal_patterns)} universal patterns")
    
    def _build_personalized_models(self):
        """Build personalized models for each listener."""
        for listener_id, profile in self.database.listener_profiles.items():
            if len(profile.responses) >= 5:  # Need enough data
                model = self._build_model_for_listener(profile)
                self.personalized_models[listener_id] = model
        
        logger.info(f"Built {len(self.personalized_models)} personalized models")
    
    def _build_model_for_listener(
        self,
        profile: ListenerProfile,
    ) -> Dict[str, Any]:
        """Build personalized model for a listener."""
        # Calculate average response patterns
        avg_response = defaultdict(float)
        for resp in profile.responses:
            for key, value in resp['response'].items():
                avg_response[key] += value
        
        avg_response = {k: v / len(profile.responses) for k, v in avg_response.items()}
        
        # Calculate sensitivity (variance in response)
        sensitivities = defaultdict(float)
        for resp in profile.responses:
            for key, value in resp['response'].items():
                sensitivities[key] += (value - avg_response[key]) ** 2
        
        sensitivities = {
            k: np.sqrt(v / len(profile.responses))
            for k, v in sensitivities.items()
        }
        
        return {
            'avg_response': dict(avg_response),
            'sensitivities': dict(sensitivities),
            'preferences': profile.preferences.copy(),
        }
    
    def _apply_personalization(
        self,
        prediction: Dict[str, float],
        model: Dict[str, Any],
    ) -> Dict[str, float]:
        """Apply personalization to prediction."""
        personalized = prediction.copy()
        
        # Adjust toward listener's typical response
        avg_response = model.get('avg_response', {})
        for key in personalized:
            if key in avg_response:
                # Blend prediction with listener's average
                personalized[key] = 0.7 * personalized[key] + 0.3 * avg_response[key]
        
        return personalized

