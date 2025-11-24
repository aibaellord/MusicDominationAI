"""
Label Stack - Marketing
Generate micro-clips, captions, emotion bars for social media.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np


def generate_micro_clip(
    audio: np.ndarray,
    sr: int,
    start_time: float,
    duration: float = 15.0,  # 15 seconds
) -> np.ndarray:
    """
    Generate micro-clip for social media.
    
    Args:
        audio: Input audio
        sr: Sample rate
        start_time: Start time in seconds
        duration: Clip duration in seconds
        
    Returns:
        Clip audio
    """
    start_sample = int(start_time * sr)
    end_sample = int((start_time + duration) * sr)
    
    if audio.ndim > 1:
        clip = audio[start_sample:end_sample, :]
    else:
        clip = audio[start_sample:end_sample]
    
    return clip.astype(np.float32)


def generate_caption(
    artist: Dict,
    emotion_features: Dict,
    hit_score: float,
) -> str:
    """
    Generate social media caption.
    
    Args:
        artist: Artist information
        emotion_features: Emotion features
        hit_score: Hit score
        
    Returns:
        Caption text
    """
    artist_name = artist.get("name", "Artist")
    
    # Generate caption based on emotion
    valence = emotion_features.get("valence", 0.5)
    arousal = emotion_features.get("arousal", 0.5)
    
    if valence > 0.7 and arousal > 0.7:
        mood = "energetic and uplifting"
    elif valence > 0.7:
        mood = "positive and smooth"
    elif arousal > 0.7:
        mood = "intense and powerful"
    else:
        mood = "emotional and deep"
    
    caption = f"🎵 {artist_name} - {mood} vibes"
    
    if hit_score > 0.7:
        caption += " | 🔥 Hot track alert!"
    
    return caption


def generate_emotion_bars(
    emotion_timeline: List[Tuple[float, float, float]],
    width: int = 100,
    height: int = 20,
) -> str:
    """
    Generate ASCII emotion bars visualization.
    
    Args:
        emotion_timeline: List of (valence, arousal, tension) tuples
        width: Bar width
        height: Bar height
        
    Returns:
        ASCII visualization string
    """
    if len(emotion_timeline) == 0:
        return ""
    
    # Create bars
    bars = []
    for valence, arousal, tension in emotion_timeline[:width]:
        # Map to bar height
        v_bar = int(valence * height)
        a_bar = int(arousal * height)
        t_bar = int(tension * height)
        
        bars.append(f"V:{'█' * v_bar} A:{'█' * a_bar} T:{'█' * t_bar}")
    
    return "\n".join(bars)


def create_marketing_package(
    artist: Dict,
    audio: np.ndarray,
    sr: int,
    emotion_features: Dict,
    hit_score: float,
) -> Dict:
    """
    Create complete marketing package.
    
    Args:
        artist: Artist information
        audio: Audio
        sr: Sample rate
        emotion_features: Emotion features
        hit_score: Hit score
        
    Returns:
        Marketing package dictionary
    """
    # Generate micro-clip (best 15 seconds)
    duration = len(audio) / sr
    clip_start = duration * 0.3  # 30% into track (usually best part)
    clip = generate_micro_clip(audio, sr, clip_start, duration=15.0)
    
    # Generate caption
    caption = generate_caption(artist, emotion_features, hit_score)
    
    # Generate emotion bars
    # Create timeline from features (simplified)
    emotion_timeline = [(emotion_features.get("valence", 0.5),
                         emotion_features.get("arousal", 0.5),
                         emotion_features.get("tension", 0.5))] * 10
    emotion_bars = generate_emotion_bars(emotion_timeline)
    
    return {
        "artist_id": artist.get("artist_id"),
        "clip_audio": clip,
        "clip_start_time": clip_start,
        "caption": caption,
        "emotion_bars": emotion_bars,
        "hashtags": ["#newmusic", "#indie", "#discovery"],
    }

