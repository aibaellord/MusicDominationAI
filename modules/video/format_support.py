"""
Video Format Support
Multi-format video support and conversion.
"""

from __future__ import annotations

from typing import List, Dict, Optional
from pathlib import Path


class VideoFormatSupport:
    """
    Manages video format support and conversion.
    """
    
    def __init__(self):
        self.supported_input_formats = [
            '.mp4', '.mov', '.avi', '.mkv', '.webm', '.flv',
            '.m4v', '.3gp', '.wmv', '.flv', '.f4v',
        ]
        
        self.supported_output_formats = [
            '.mp4', '.mov', '.webm',
        ]
        
        self.format_codecs = {
            '.mp4': {'video': 'h264', 'audio': 'aac'},
            '.mov': {'video': 'h264', 'audio': 'aac'},
            '.webm': {'video': 'vp9', 'audio': 'opus'},
        }
    
    def is_supported(self, file_path: str) -> bool:
        """Check if video format is supported."""
        ext = Path(file_path).suffix.lower()
        return ext in self.supported_input_formats
    
    def get_format_info(self, file_path: str) -> Dict:
        """Get format information for video file."""
        ext = Path(file_path).suffix.lower()
        
        return {
            "extension": ext,
            "is_supported": self.is_supported(file_path),
            "codecs": self.format_codecs.get(ext, {}),
        }
    
    def convert_format(
        self,
        input_path: str,
        output_path: str,
        target_format: Optional[str] = None,
    ) -> bool:
        """
        Convert video to different format.
        
        Args:
            input_path: Input video path
            output_path: Output video path
            target_format: Target format (if None, inferred from output_path)
            
        Returns:
            True if successful
        """
        if target_format is None:
            target_format = Path(output_path).suffix.lower()
        
        if target_format not in self.supported_output_formats:
            raise ValueError(f"Unsupported output format: {target_format}")
        
        codecs = self.format_codecs.get(target_format, {})
        
        cmd = [
            'ffmpeg',
            '-i', input_path,
            '-c:v', codecs.get('video', 'copy'),
            '-c:a', codecs.get('audio', 'copy'),
            '-y',
            output_path,
        ]
        
        try:
            subprocess.run(cmd, check=True, capture_output=True)
            return True
        except subprocess.CalledProcessError:
            return False

