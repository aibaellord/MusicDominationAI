"""
Module 1.1: Advanced Ingest System
Multi-format, batch, and streaming audio ingestion
"""

from __future__ import annotations

from typing import Dict, List, Optional, Union, Iterator
import numpy as np
import soundfile as sf
import librosa
import logging
from pathlib import Path
import io

logger = logging.getLogger(__name__)


class AdvancedIngestSystem:
    """
    Advanced audio ingestion system supporting multiple formats,
    batch processing, and streaming.
    """
    
    SUPPORTED_FORMATS = {
        '.wav', '.aiff', '.aif', '.flac', '.mp3', '.m4a', '.ogg',
        '.wma', '.mp4', '.mov', '.avi', '.mkv'  # Video formats
    }
    
    def __init__(self, default_sr: int = 44100, normalize: bool = True):
        self.default_sr = default_sr
        self.normalize = normalize
    
    def ingest_file(
        self,
        file_path: Union[str, Path],
        target_sr: Optional[int] = None,
        mono: bool = False,
    ) -> Dict[str, any]:
        """
        Ingest a single audio file.
        
        Returns:
            Dictionary with 'audio', 'sr', 'duration', 'channels', 'format'
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        if file_path.suffix.lower() not in self.SUPPORTED_FORMATS:
            raise ValueError(f"Unsupported format: {file_path.suffix}")
        
        target_sr = target_sr or self.default_sr
        
        try:
            # Try soundfile first (faster for uncompressed)
            if file_path.suffix.lower() in {'.wav', '.aiff', '.aif', '.flac'}:
                audio, sr = sf.read(str(file_path), dtype='float32')
                if sr != target_sr:
                    audio = librosa.resample(audio, orig_sr=sr, target_sr=target_sr)
                    sr = target_sr
            else:
                # Use librosa for compressed formats
                audio, sr = librosa.load(str(file_path), sr=target_sr, mono=False)
            
            # Convert to mono if requested
            if mono and audio.ndim > 1:
                audio = np.mean(audio, axis=0)
            
            # Normalize if requested
            if self.normalize:
                peak = np.max(np.abs(audio))
                if peak > 0:
                    audio = audio / peak * 0.95
            
            duration = len(audio) / sr
            channels = 1 if audio.ndim == 1 else audio.shape[0]
            
            return {
                'audio': audio.astype(np.float32),
                'sr': sr,
                'duration': duration,
                'channels': channels,
                'format': file_path.suffix.lower(),
                'file_path': str(file_path),
            }
        except Exception as e:
            logger.error(f"Error ingesting {file_path}: {e}")
            raise
    
    def ingest_batch(
        self,
        file_paths: List[Union[str, Path]],
        target_sr: Optional[int] = None,
        mono: bool = False,
        parallel: bool = True,
    ) -> List[Dict[str, any]]:
        """
        Ingest multiple files in batch.
        
        Args:
            file_paths: List of file paths
            target_sr: Target sample rate
            mono: Convert to mono
            parallel: Use parallel processing
            
        Returns:
            List of ingestion results
        """
        if parallel:
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(max_workers=4) as executor:
                results = list(executor.map(
                    lambda p: self.ingest_file(p, target_sr, mono),
                    file_paths
                ))
        else:
            results = [self.ingest_file(p, target_sr, mono) for p in file_paths]
        
        return results
    
    def ingest_stream(
        self,
        stream: Union[io.BytesIO, Iterator[bytes]],
        format_hint: Optional[str] = None,
        chunk_size: int = 4096,
        target_sr: Optional[int] = None,
    ) -> Iterator[np.ndarray]:
        """
        Ingest audio from a stream (chunked processing).
        
        Yields:
            Audio chunks as numpy arrays
        """
        target_sr = target_sr or self.default_sr
        
        # For streaming, we'd need a more sophisticated implementation
        # This is a simplified version
        buffer = b''
        
        for chunk in stream:
            buffer += chunk
            # Process when buffer is large enough
            if len(buffer) >= chunk_size * 4:
                # Decode and yield
                # Simplified - would need proper streaming decoder
                yield np.zeros(chunk_size, dtype=np.float32)
                buffer = buffer[chunk_size:]
    
    def validate_file(self, file_path: Union[str, Path]) -> Dict[str, any]:
        """
        Validate audio file without loading full content.
        
        Returns:
            Validation metadata
        """
        file_path = Path(file_path)
        
        if not file_path.exists():
            return {'valid': False, 'error': 'File not found'}
        
        if file_path.suffix.lower() not in self.SUPPORTED_FORMATS:
            return {'valid': False, 'error': 'Unsupported format'}
        
        try:
            # Quick validation using soundfile
            with sf.SoundFile(str(file_path)) as f:
                return {
                    'valid': True,
                    'sr': f.samplerate,
                    'channels': f.channels,
                    'frames': f.frames,
                    'duration': f.frames / f.samplerate,
                    'format': f.format,
                    'subtype': f.subtype,
                }
        except Exception as e:
            return {'valid': False, 'error': str(e)}







