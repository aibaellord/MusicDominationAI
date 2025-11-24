"""
Complete Video Processing Pipeline
End-to-end video processing with audio extraction, processing, and re-embedding.
"""

from __future__ import annotations

from typing import Dict, Optional, Tuple
import numpy as np
import subprocess
import tempfile
from pathlib import Path
import soundfile as sf

from modules.video.audio_extractor import VideoAudioExtractor
from modules.video.platform_optimizer import VideoPlatformOptimizer


class CompleteVideoPipeline:
    """
    Complete video processing pipeline.
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        self.extractor = VideoAudioExtractor()
        self.optimizer = VideoPlatformOptimizer(sr=sr)
    
    def process_video(
        self,
        video_path: str,
        output_path: str,
        platform: str = "youtube",
        mode: str = "maximum",
    ) -> Dict:
        """
        Process complete video: extract → process → re-embed.
        
        Args:
            video_path: Input video path
            output_path: Output video path
            platform: Target platform
            mode: Processing mode
            
        Returns:
            Processing report
        """
        report = {
            "steps": [],
            "errors": [],
        }
        
        try:
            # Step 1: Extract audio
            report["steps"].append("Extracting audio from video...")
            audio, metadata = self.extractor.extract_audio(video_path, sr=self.sr)
            report["audio_metadata"] = metadata
            
            # Step 2: Process audio with maximum quality
            report["steps"].append("Processing audio with maximum quality...")
            processed_audio = self.optimizer.optimize_for_platform(audio, platform)
            
            # Step 3: Re-embed audio into video
            report["steps"].append("Re-embedding audio into video...")
            self._reembed_audio(video_path, processed_audio, output_path)
            
            report["steps"].append("Complete!")
            report["success"] = True
            
        except Exception as e:
            report["errors"].append(str(e))
            report["success"] = False
        
        return report
    
    def _reembed_audio(
        self,
        video_path: str,
        audio: np.ndarray,
        output_path: str,
    ):
        """Re-embed processed audio into video."""
        # Save audio to temporary file
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp_audio:
            tmp_audio_path = tmp_audio.name
            sf.write(tmp_audio_path, audio, self.sr)
        
        try:
            # Use ffmpeg to re-embed audio
            cmd = [
                'ffmpeg',
                '-i', str(video_path),
                '-i', tmp_audio_path,
                '-c:v', 'copy',  # Copy video without re-encoding
                '-c:a', 'aac',  # Audio codec
                '-map', '0:v:0',  # Use video from first input
                '-map', '1:a:0',  # Use audio from second input
                '-y',  # Overwrite
                str(output_path),
            ]
            
            subprocess.run(cmd, check=True, capture_output=True)
            
        finally:
            # Clean up temp file
            try:
                Path(tmp_audio_path).unlink()
            except:
                pass
