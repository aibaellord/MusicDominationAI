"""
Infinite Canvas Interface
Semantic timeline: replace waveform with semantic blocks (intro → rise → drop → calm).
Move moods, not waveforms. Aurora recomposes transitions in real-time.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np


# Semantic block types
SEMANTIC_BLOCKS = [
    "intro",
    "verse",
    "pre_chorus",
    "chorus",
    "bridge",
    "drop",
    "breakdown",
    "outro",
    "calm",
    "rise",
    "build",
    "release",
]


class SemanticBlock:
    """Represents a semantic block in the timeline."""
    
    def __init__(
        self,
        block_type: str,
        start_time: float,
        duration: float,
        emotion: Optional[np.ndarray] = None,
        metadata: Optional[Dict] = None,
    ):
        self.block_type = block_type
        self.start_time = start_time
        self.duration = duration
        self.end_time = start_time + duration
        self.emotion = emotion or np.array([0.5, 0.5, 0.5], dtype=np.float32)
        self.metadata = metadata or {}
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "block_type": self.block_type,
            "start_time": self.start_time,
            "duration": self.duration,
            "end_time": self.end_time,
            "emotion": self.emotion.tolist(),
            "metadata": self.metadata,
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> SemanticBlock:
        """Create from dictionary."""
        return cls(
            block_type=data["block_type"],
            start_time=data["start_time"],
            duration=data["duration"],
            emotion=np.array(data.get("emotion", [0.5, 0.5, 0.5]), dtype=np.float32),
            metadata=data.get("metadata", {}),
        )


class SemanticTimeline:
    """
    Semantic timeline for infinite canvas interface.
    """
    
    def __init__(self):
        self.blocks: List[SemanticBlock] = []
    
    def add_block(
        self,
        block_type: str,
        start_time: float,
        duration: float,
        emotion: Optional[np.ndarray] = None,
    ):
        """Add semantic block to timeline."""
        block = SemanticBlock(block_type, start_time, duration, emotion)
        self.blocks.append(block)
        self._sort_blocks()
    
    def _sort_blocks(self):
        """Sort blocks by start time."""
        self.blocks.sort(key=lambda b: b.start_time)
    
    def move_block(
        self,
        block_index: int,
        new_start_time: float,
    ):
        """Move block to new position."""
        if 0 <= block_index < len(self.blocks):
            block = self.blocks[block_index]
            block.start_time = new_start_time
            block.end_time = new_start_time + block.duration
            self._sort_blocks()
    
    def resize_block(
        self,
        block_index: int,
        new_duration: float,
    ):
        """Resize block duration."""
        if 0 <= block_index < len(self.blocks):
            block = self.blocks[block_index]
            block.duration = new_duration
            block.end_time = block.start_time + new_duration
            self._sort_blocks()
    
    def delete_block(self, block_index: int):
        """Delete block."""
        if 0 <= block_index < len(self.blocks):
            self.blocks.pop(block_index)
    
    def get_block_at_time(self, time: float) -> Optional[SemanticBlock]:
        """Get block at given time."""
        for block in self.blocks:
            if block.start_time <= time < block.end_time:
                return block
        return None
    
    def recompose_transitions(
        self,
        audio: np.ndarray,
        sr: int,
    ) -> np.ndarray:
        """
        Recompose transitions between blocks in real-time.
        
        Args:
            audio: Input audio
            sr: Sample rate
            
        Returns:
            Recomposed audio
        """
        if len(self.blocks) < 2:
            return audio
        
        processed = audio.copy()
        
        # Process transitions between blocks
        for i in range(len(self.blocks) - 1):
            block1 = self.blocks[i]
            block2 = self.blocks[i + 1]
            
            # Transition region
            transition_start = block1.end_time - 0.5  # 0.5s before end
            transition_end = block2.start_time + 0.5  # 0.5s after start
            
            start_sample = int(transition_start * sr)
            end_sample = int(transition_end * sr)
            
            if 0 <= start_sample < end_sample < len(processed):
                transition_region = processed[start_sample:end_sample]
                
                # Create crossfade based on emotion difference
                emotion_diff = np.linalg.norm(block1.emotion - block2.emotion)
                
                # Longer crossfade for larger emotion differences
                crossfade_duration = min(1.0, 0.5 + emotion_diff * 0.5)
                crossfade_samples = int(crossfade_duration * sr)
                
                if crossfade_samples < len(transition_region):
                    # Create crossfade envelope
                    fade_out = np.linspace(1.0, 0.0, crossfade_samples)
                    fade_in = np.linspace(0.0, 1.0, crossfade_samples)
                    
                    # Apply crossfade
                    transition_region[:crossfade_samples] *= fade_out
                    transition_region[-crossfade_samples:] *= fade_in
                    
                    processed[start_sample:end_sample] = transition_region
        
        return processed.astype(np.float32)
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "blocks": [block.to_dict() for block in self.blocks],
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> SemanticTimeline:
        """Create from dictionary."""
        timeline = cls()
        timeline.blocks = [
            SemanticBlock.from_dict(block_data)
            for block_data in data.get("blocks", [])
        ]
        timeline._sort_blocks()
        return timeline


def detect_semantic_blocks(
    audio: np.ndarray,
    sr: int,
    emotion_timeline: List[Tuple[float, np.ndarray]],
) -> SemanticTimeline:
    """
    Automatically detect semantic blocks from audio and emotion.
    
    Args:
        audio: Input audio
        sr: Sample rate
        emotion_timeline: Emotion timeline
        
    Returns:
        Semantic timeline
    """
    timeline = SemanticTimeline()
    
    duration = len(audio) / sr
    
    # Simple detection: divide into sections based on emotion changes
    if len(emotion_timeline) > 1:
        # Find emotion change points
        emotion_values = [e[1] for e in emotion_timeline]
        emotion_magnitudes = [np.linalg.norm(e) for e in emotion_values]
        
        # Detect peaks and valleys
        from scipy import signal
        peaks, _ = signal.find_peaks(emotion_magnitudes, distance=len(emotion_magnitudes) // 10)
        
        # Create blocks between peaks
        block_times = [0.0] + [emotion_timeline[p][0] for p in peaks] + [duration]
        
        block_types = ["intro", "verse", "chorus", "bridge", "outro"]
        
        for i in range(len(block_times) - 1):
            start = block_times[i]
            end = block_times[i + 1]
            block_type = block_types[i % len(block_types)]
            
            # Get emotion for this block
            block_emotion = None
            for t, emotion in emotion_timeline:
                if start <= t < end:
                    block_emotion = emotion
                    break
            
            timeline.add_block(block_type, start, end - start, block_emotion)
    else:
        # Default: single block
        timeline.add_block("intro", 0.0, duration)
    
    return timeline

