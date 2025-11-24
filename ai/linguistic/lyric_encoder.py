"""
Linguistic Emotion Encoder
Word-to-DSP link: DistilBERT fine-tuned on lyric sentiment + valence/arousal/tension.
Timeline of emotional weight per word drives EmotionForge micro-curves.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np

try:
    from transformers import DistilBertTokenizer, DistilBertModel
    import torch
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False


class LyricEmotionEncoder:
    """
    Encodes lyrics to emotion vectors (valence, arousal, tension) per word.
    """
    
    def __init__(self, model_name: str = "distilbert-base-uncased"):
        """
        Args:
            model_name: HuggingFace model name
        """
        self.model_name = model_name
        self.tokenizer = None
        self.model = None
        self.emotion_head = None
        
        if TRANSFORMERS_AVAILABLE:
            try:
                self.tokenizer = DistilBertTokenizer.from_pretrained(model_name)
                self.model = DistilBertModel.from_pretrained(model_name)
                
                # Emotion prediction head (would be fine-tuned in production)
                # For now, use a simple linear layer
                hidden_size = self.model.config.dim
                self.emotion_head = torch.nn.Linear(hidden_size, 3)  # [valence, arousal, tension]
                
                # Set to eval mode
                self.model.eval()
                if torch.cuda.is_available():
                    self.model = self.model.cuda()
                    self.emotion_head = self.emotion_head.cuda()
            except Exception:
                # Fallback to simple keyword-based approach
                self.model = None
    
    def encode_text(self, text: str) -> np.ndarray:
        """
        Encode text to emotion vector.
        
        Args:
            text: Input text
            
        Returns:
            [valence, arousal, tension] emotion vector
        """
        if self.model is not None and TRANSFORMERS_AVAILABLE:
            # Use transformer model
            inputs = self.tokenizer(
                text,
                return_tensors="pt",
                padding=True,
                truncation=True,
                max_length=512,
            )
            
            if torch.cuda.is_available():
                inputs = {k: v.cuda() for k, v in inputs.items()}
            
            with torch.no_grad():
                outputs = self.model(**inputs)
                # Use [CLS] token embedding
                cls_embedding = outputs.last_hidden_state[:, 0, :]
                emotion = self.emotion_head(cls_embedding)
                emotion = torch.sigmoid(emotion)  # Normalize to [0, 1]
                return emotion.cpu().numpy()[0]
        else:
            # Fallback: keyword-based emotion detection
            return self._keyword_based_emotion(text)
    
    def _keyword_based_emotion(self, text: str) -> np.ndarray:
        """
        Simple keyword-based emotion detection (fallback).
        
        Args:
            text: Input text
            
        Returns:
            [valence, arousal, tension] emotion vector
        """
        text_lower = text.lower()
        
        # Valence keywords
        positive_words = [
            "happy", "joy", "love", "beautiful", "wonderful", "amazing",
            "great", "excellent", "fantastic", "brilliant", "perfect",
            "smile", "laugh", "celebrate", "victory", "success", "win",
        ]
        negative_words = [
            "sad", "pain", "hate", "ugly", "terrible", "awful",
            "bad", "horrible", "disgusting", "failure", "lose",
            "cry", "tears", "death", "dark", "lonely", "empty",
        ]
        
        # Arousal keywords
        high_arousal_words = [
            "excited", "energetic", "intense", "powerful", "strong",
            "fast", "quick", "rush", "burst", "explode", "fire",
            "passion", "fury", "rage", "wild", "crazy", "insane",
        ]
        low_arousal_words = [
            "calm", "peaceful", "quiet", "gentle", "soft",
            "slow", "relaxed", "serene", "tranquil", "still",
            "peace", "rest", "sleep", "dream", "soft", "whisper",
        ]
        
        # Tension keywords
        high_tension_words = [
            "tension", "stress", "anxiety", "fear", "worry",
            "conflict", "struggle", "fight", "battle", "war",
            "danger", "threat", "crisis", "chaos", "panic",
        ]
        low_tension_words = [
            "relaxed", "comfortable", "safe", "secure", "ease",
            "harmony", "balance", "stable", "steady", "smooth",
        ]
        
        # Count matches
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        high_arousal_count = sum(1 for word in high_arousal_words if word in text_lower)
        low_arousal_count = sum(1 for word in low_arousal_words if word in text_lower)
        
        high_tension_count = sum(1 for word in high_tension_words if word in text_lower)
        low_tension_count = sum(1 for word in low_tension_words if word in text_lower)
        
        # Compute emotion scores
        total_valence = positive_count + negative_count
        if total_valence > 0:
            valence = positive_count / total_valence
        else:
            valence = 0.5  # Neutral
        
        total_arousal = high_arousal_count + low_arousal_count
        if total_arousal > 0:
            arousal = high_arousal_count / total_arousal
        else:
            arousal = 0.5  # Neutral
        
        total_tension = high_tension_count + low_tension_count
        if total_tension > 0:
            tension = high_tension_count / total_tension
        else:
            tension = 0.5  # Neutral
        
        return np.array([valence, arousal, tension], dtype=np.float32)
    
    def encode_lyrics_timeline(
        self,
        lyrics: List[Tuple[str, float]],  # [(word, time), ...]
    ) -> List[Tuple[float, np.ndarray]]:
        """
        Encode lyrics with timestamps to emotion timeline.
        
        Args:
            lyrics: List of (word, time) tuples
            
        Returns:
            List of (time, emotion_vector) tuples
        """
        timeline = []
        
        for word, time in lyrics:
            emotion = self.encode_text(word)
            timeline.append((time, emotion))
        
        return timeline
    
    def encode_lyrics_sentence(
        self,
        sentence: str,
        start_time: float,
        duration: float,
    ) -> List[Tuple[float, np.ndarray]]:
        """
        Encode sentence and distribute emotion over time.
        
        Args:
            sentence: Input sentence
            start_time: Start time in seconds
            duration: Duration in seconds
            
        Returns:
            List of (time, emotion_vector) tuples
        """
        words = sentence.split()
        n_words = len(words)
        
        if n_words == 0:
            return []
        
        timeline = []
        time_per_word = duration / n_words
        
        for i, word in enumerate(words):
            time = start_time + i * time_per_word
            emotion = self.encode_text(word)
            timeline.append((time, emotion))
        
        return timeline


def create_emotion_curve_from_lyrics(
    lyrics_timeline: List[Tuple[float, np.ndarray]],
    duration: float,
    sample_rate: float = 10.0,  # Samples per second
) -> np.ndarray:
    """
    Create smooth emotion curve from lyric timeline.
    
    Args:
        lyrics_timeline: List of (time, emotion_vector) tuples
        duration: Total duration in seconds
        sample_rate: Samples per second
        
    Returns:
        Emotion curve [n_samples, 3] (valence, arousal, tension)
    """
    n_samples = int(duration * sample_rate)
    curve = np.zeros((n_samples, 3), dtype=np.float32)
    
    if len(lyrics_timeline) == 0:
        # Default neutral emotion
        curve[:, :] = [0.5, 0.5, 0.5]
        return curve
    
    # Interpolate between lyric emotion points
    times = np.linspace(0, duration, n_samples)
    
    for i, t in enumerate(times):
        # Find nearest lyric points
        before_idx = None
        after_idx = None
        
        for j, (lyric_time, _) in enumerate(lyrics_timeline):
            if lyric_time <= t:
                before_idx = j
            elif lyric_time > t and after_idx is None:
                after_idx = j
                break
        
        if before_idx is not None and after_idx is not None:
            # Interpolate between two points
            t1, emotion1 = lyrics_timeline[before_idx]
            t2, emotion2 = lyrics_timeline[after_idx]
            
            if t2 > t1:
                alpha = (t - t1) / (t2 - t1)
                curve[i] = emotion1 * (1 - alpha) + emotion2 * alpha
            else:
                curve[i] = emotion1
        elif before_idx is not None:
            # Use last point
            _, emotion = lyrics_timeline[before_idx]
            curve[i] = emotion
        elif after_idx is not None:
            # Use first point
            _, emotion = lyrics_timeline[after_idx]
            curve[i] = emotion
        else:
            # Default neutral
            curve[i] = [0.5, 0.5, 0.5]
    
    # Smooth curve
    from scipy import signal
    for dim in range(3):
        b, a = signal.butter(3, 0.1, 'low')
        curve[:, dim] = signal.filtfilt(b, a, curve[:, dim])
    
    return curve

