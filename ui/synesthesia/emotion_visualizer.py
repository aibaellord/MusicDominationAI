"""
Emotion-to-Color Feedback UI
Synesthetic production: emotion vectors → gradient timeline
HSV mapping: valence→hue, arousal→saturation, tension→value
"""

from __future__ import annotations

from typing import List, Optional, Tuple

import numpy as np


def emotion_to_hsv(
    valence: float,
    arousal: float,
    tension: float,
) -> Tuple[float, float, float]:
    """
    Convert emotion vector to HSV color.
    
    Args:
        valence: Valence (0-1, negative to positive emotion)
        arousal: Arousal (0-1, calm to excited)
        tension: Tension (0-1, relaxed to tense)
        
    Returns:
        (hue, saturation, value) in [0, 1]
    """
    # Valence → Hue (0-360° mapped to 0-1)
    # Negative valence (sad) = blue/purple (240-300°)
    # Positive valence (happy) = yellow/red (0-60°)
    # Neutral = green (120°)
    
    if valence < 0.5:
        # Negative: blue to purple (240-300°)
        hue = 240.0 + (valence / 0.5) * 60.0  # 240-300°
    else:
        # Positive: yellow to red (60-0°)
        hue = 60.0 - ((valence - 0.5) / 0.5) * 60.0  # 60-0°
        if hue < 0:
            hue += 360.0
    
    hue_normalized = hue / 360.0
    
    # Arousal → Saturation (0-1)
    saturation = arousal
    
    # Tension → Value/Brightness (0-1)
    # High tension = darker, low tension = brighter
    value = 1.0 - tension * 0.5  # Keep some brightness
    
    return (hue_normalized, saturation, value)


def hsv_to_rgb(h: float, s: float, v: float) -> Tuple[int, int, int]:
    """
    Convert HSV to RGB.
    
    Args:
        h: Hue (0-1)
        s: Saturation (0-1)
        v: Value (0-1)
        
    Returns:
        (r, g, b) in [0, 255]
    """
    h = h * 360.0
    
    c = v * s
    x = c * (1 - abs((h / 60.0) % 2 - 1))
    m = v - c
    
    if 0 <= h < 60:
        r, g, b = c, x, 0
    elif 60 <= h < 120:
        r, g, b = x, c, 0
    elif 120 <= h < 180:
        r, g, b = 0, c, x
    elif 180 <= h < 240:
        r, g, b = 0, x, c
    elif 240 <= h < 300:
        r, g, b = x, 0, c
    else:  # 300 <= h < 360
        r, g, b = c, 0, x
    
    r = int((r + m) * 255)
    g = int((g + m) * 255)
    b = int((b + m) * 255)
    
    return (r, g, b)


def emotion_to_rgb(
    valence: float,
    arousal: float,
    tension: float,
) -> Tuple[int, int, int]:
    """
    Convert emotion vector directly to RGB.
    
    Args:
        valence: Valence (0-1)
        arousal: Arousal (0-1)
        tension: Tension (0-1)
        
    Returns:
        (r, g, b) in [0, 255]
    """
    h, s, v = emotion_to_hsv(valence, arousal, tension)
    return hsv_to_rgb(h, s, v)


def create_emotion_gradient(
    emotion_timeline: List[Tuple[float, float, float]],
    num_points: int = 100,
) -> List[Tuple[int, int, int]]:
    """
    Create gradient timeline from emotion vectors.
    
    Args:
        emotion_timeline: List of (valence, arousal, tension) tuples over time
        num_points: Number of gradient points
        
    Returns:
        List of RGB colors for gradient
    """
    if len(emotion_timeline) == 0:
        return [(128, 128, 128)] * num_points  # Gray default
    
    # Interpolate emotion timeline to num_points
    n = len(emotion_timeline)
    indices = np.linspace(0, n - 1, num_points)
    
    colors = []
    for idx in indices:
        i = int(idx)
        t = idx - i
        
        if i < n - 1:
            # Interpolate between two emotion vectors
            v1, a1, t1 = emotion_timeline[i]
            v2, a2, t2 = emotion_timeline[i + 1]
            
            valence = v1 + (v2 - v1) * t
            arousal = a1 + (a2 - a1) * t
            tension = t1 + (t2 - t1) * t
        else:
            # Last point
            valence, arousal, tension = emotion_timeline[-1]
        
        # Convert to RGB
        rgb = emotion_to_rgb(valence, arousal, tension)
        colors.append(rgb)
    
    return colors


def spectral_tilt_to_hue(
    audio: np.ndarray,
    sr: int,
    window_size: float = 0.1,
) -> np.ndarray:
    """
    Compute spectral tilt and map to perceived hue.
    
    Args:
        audio: Input audio
        sr: Sample rate
        window_size: Window size in seconds
        
    Returns:
        Hue values over time (0-1)
    """
    import librosa
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
    else:
        mono = audio
    
    # Compute spectrogram
    n_fft = 2048
    hop_length = int(window_size * sr)
    S = librosa.stft(mono, n_fft=n_fft, hop_length=hop_length)
    magnitude = np.abs(S)
    
    # Compute spectral centroid (brightness indicator)
    freqs = librosa.fft_frequencies(sr=sr, n_fft=n_fft)
    
    hues = []
    for t in range(magnitude.shape[1]):
        mag = magnitude[:, t]
        
        # Spectral centroid
        centroid = np.sum(freqs * mag) / (np.sum(mag) + 1e-12)
        
        # Map centroid to hue
        # Low frequencies (bass) → red/orange
        # Mid frequencies → yellow/green
        # High frequencies → blue/purple
        
        if centroid < 500:
            # Bass: red/orange (0-60°)
            hue = (centroid / 500.0) * 60.0 / 360.0
        elif centroid < 2000:
            # Mid: yellow/green (60-120°)
            hue = (60.0 + (centroid - 500.0) / 1500.0 * 60.0) / 360.0
        elif centroid < 8000:
            # High-mid: green/cyan (120-180°)
            hue = (120.0 + (centroid - 2000.0) / 6000.0 * 60.0) / 360.0
        else:
            # High: blue/purple (180-300°)
            hue = (180.0 + min((centroid - 8000.0) / 12000.0 * 120.0, 120.0)) / 360.0
        
        hues.append(hue)
    
    return np.array(hues, dtype=np.float32)


def apply_color_correction_to_sound(
    audio: np.ndarray,
    sr: int,
    target_hue: float,
    strength: float = 0.3,
) -> np.ndarray:
    """
    Apply "color correction" to sound by adjusting spectral tilt toward perceived hue.
    
    Args:
        audio: Input audio
        sr: Sample rate
        target_hue: Target hue (0-1)
        strength: Adjustment strength (0-1)
        
    Returns:
        Processed audio with spectral tilt adjusted
    """
    if strength <= 0:
        return audio
    
    import librosa
    
    if audio.ndim > 1:
        mono = np.mean(audio, axis=1)
        is_mono = False
    else:
        mono = audio
        is_mono = True
    
    # Map hue to frequency emphasis
    # Red (0°) → emphasize low frequencies
    # Yellow (60°) → emphasize low-mid frequencies
    # Green (120°) → emphasize mid frequencies
    # Cyan (180°) → emphasize mid-high frequencies
    # Blue (240°) → emphasize high frequencies
    # Purple (300°) → emphasize very high frequencies
    
    hue_deg = target_hue * 360.0
    
    # Determine frequency emphasis
    if hue_deg < 60:
        # Red: boost 20-200 Hz
        boost_freq = 100.0
        boost_gain_db = strength * 3.0
    elif hue_deg < 120:
        # Yellow: boost 200-1000 Hz
        boost_freq = 500.0
        boost_gain_db = strength * 2.0
    elif hue_deg < 180:
        # Green: boost 1000-3000 Hz
        boost_freq = 2000.0
        boost_gain_db = strength * 2.0
    elif hue_deg < 240:
        # Cyan: boost 3000-8000 Hz
        boost_freq = 5000.0
        boost_gain_db = strength * 2.0
    elif hue_deg < 300:
        # Blue: boost 8000-15000 Hz
        boost_freq = 10000.0
        boost_gain_db = strength * 3.0
    else:
        # Purple: boost 15000+ Hz
        boost_freq = 18000.0
        boost_gain_db = strength * 2.0
    
    # Apply EQ boost
    from dsp.eq import apply_parametric_eq
    processed = apply_parametric_eq(
        mono,
        sr,
        [(boost_freq, boost_gain_db, 2.0)],
    )
    
    if is_mono:
        return processed.astype(np.float32)
    else:
        # Apply to all channels
        out = np.zeros_like(audio, dtype=np.float32)
        for ch in range(audio.shape[1]):
            out[:, ch] = processed
        return out


def generate_emotion_timeline_colors(
    emotion_timeline: List[Tuple[float, float, float]],
    duration: float,
    fps: float = 30.0,
) -> List[Tuple[float, Tuple[int, int, int]]]:
    """
    Generate color timeline for visualization.
    
    Args:
        emotion_timeline: List of (valence, arousal, tension) tuples
        duration: Duration in seconds
        fps: Frames per second for visualization
        
    Returns:
        List of (time, rgb_color) tuples
    """
    num_frames = int(duration * fps)
    colors = create_emotion_gradient(emotion_timeline, num_frames)
    
    timeline = []
    for i, color in enumerate(colors):
        time = i / fps
        timeline.append((time, color))
    
    return timeline


def export_gradient_css(
    emotion_timeline: List[Tuple[float, float, float]],
    num_stops: int = 10,
) -> str:
    """
    Export gradient as CSS linear-gradient string.
    
    Args:
        emotion_timeline: List of (valence, arousal, tension) tuples
        num_stops: Number of gradient stops
        
    Returns:
        CSS linear-gradient string
    """
    colors = create_emotion_gradient(emotion_timeline, num_stops)
    
    stops = []
    for i, (r, g, b) in enumerate(colors):
        percent = (i / (len(colors) - 1)) * 100.0 if len(colors) > 1 else 0.0
        stops.append(f"rgb({r}, {g}, {b}) {percent:.1f}%")
    
    return f"linear-gradient(to right, {', '.join(stops)})"

