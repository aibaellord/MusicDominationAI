"""
Video Audio Extraction
Extract audio from video files with synchronization.
"""

from __future__ import annotations

from typing import Dict, Optional, Tuple
import numpy as np
import subprocess
import tempfile
from pathlib import Path
import soundfile as sf


class VideoAudioExtractor:
    """
    Extracts audio from video files.
    """
    
    def __init__(self):
        self.supported_formats = {'.mp4', '.mov', '.avi', '.mkv', '.webm', '.flv'}
    
    def extract_audio(
        self,
        video_path: str,
        output_path: Optional[str] = None,
        sr: int = 44100,
    ) -> Tuple[np.ndarray, Dict]:
        """
        Extract audio from video file.
        
        Args:
            video_path: Path to video file
            output_path: Optional output path for audio
            sr: Target sample rate
            
        Returns:
            (audio_array, metadata)
        """
        video_path_obj = Path(video_path)
        
        if not video_path_obj.exists():
            raise FileNotFoundError(f"Video file not found: {video_path}")
        
        if video_path_obj.suffix.lower() not in self.supported_formats:
            raise ValueError(f"Unsupported video format: {video_path_obj.suffix}")
        
        # Use ffmpeg to extract audio
        if output_path is None:
            output_file = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
            output_path = output_file.name
            output_file.close()
        
        try:
            # Extract audio using ffmpeg
            cmd = [
                'ffmpeg',
                '-i', str(video_path),
                '-vn',  # No video
                '-acodec', 'pcm_s16le',  # PCM 16-bit
                '-ar', str(sr),  # Sample rate
                '-ac', '2',  # Stereo
                '-y',  # Overwrite
                str(output_path),
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True,
            )
            
            # Load extracted audio
            audio, sr_actual = sf.read(output_path, dtype='float32')
            
            # Get video metadata
            metadata = self._get_video_metadata(video_path)
            
            return audio, metadata
            
        except subprocess.CalledProcessError as e:
            raise RuntimeError(f"FFmpeg extraction failed: {e.stderr}")
        finally:
            # Clean up temp file if we created it
            if output_path and Path(output_path).exists() and output_path != video_path:
                try:
                    Path(output_path).unlink()
                except:
                    pass
    
    def _get_video_metadata(self, video_path: str) -> Dict:
        """Get video metadata using ffprobe."""
        try:
            cmd = [
                'ffprobe',
                '-v', 'quiet',
                '-print_format', 'json',
                '-show_format',
                '-show_streams',
                str(video_path),
            ]
            
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                check=True,
            )
            
            import json
            metadata = json.loads(result.stdout)
            
            return {
                "duration": float(metadata.get("format", {}).get("duration", 0)),
                "video_codec": None,  # Would extract from streams
                "audio_codec": None,  # Would extract from streams
                "resolution": None,  # Would extract from streams
                "fps": None,  # Would extract from streams
            }
        except:
            return {}
