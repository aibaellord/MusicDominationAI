"""
Cloud Distributed Processing
Distributed processing infrastructure for 360-module system
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple
import numpy as np
import logging
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import asyncio

logger = logging.getLogger(__name__)


class Distributed360Processor:
    """
    Distributed processing for 360-module system.
    """
    
    def __init__(self, max_workers: int = 4, use_gpu: bool = False):
        self.max_workers = max_workers
        self.use_gpu = use_gpu
        self.executor = None
        logger.info(f"Distributed360Processor initialized (workers={max_workers}, GPU={use_gpu})")
    
    def process_batch(
        self,
        audio_files: List[str],
        config: Dict,
    ) -> List[Tuple[str, np.ndarray, Dict]]:
        """
        Process batch of audio files in parallel.
        
        Args:
            audio_files: List of audio file paths
            config: Processing configuration
            
        Returns:
            List of (file_path, processed_audio, metadata) tuples
        """
        from modules.360_system import System360Orchestrator
        
        orchestrator = System360Orchestrator(sr=config.get('sr', 44100))
        
        # Process in parallel
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = [
                executor.submit(self._process_single, orchestrator, file_path, config)
                for file_path in audio_files
            ]
            
            results = [future.result() for future in futures]
        
        return results
    
    def _process_single(
        self,
        orchestrator,
        file_path: str,
        config: Dict,
    ) -> Tuple[str, np.ndarray, Dict]:
        """Process single audio file"""
        import soundfile as sf
        
        # Load audio
        audio, sr = sf.read(file_path, dtype='float32')
        
        # Process
        processed_audio, metadata = orchestrator.process_complete_pipeline(
            audio=audio,
            mode=config.get('mode', 'maximum'),
            target_emotion=config.get('target_emotion'),
            **config.get('kwargs', {}),
        )
        
        return (file_path, processed_audio, metadata)
    
    async def process_stream(
        self,
        audio_stream,
        config: Dict,
    ) -> Tuple[np.ndarray, Dict]:
        """
        Process streaming audio.
        
        Args:
            audio_stream: Async audio stream
            config: Processing configuration
            
        Returns:
            (processed_audio, metadata)
        """
        from modules.360_system import System360Orchestrator
        
        orchestrator = System360Orchestrator(sr=config.get('sr', 44100))
        
        # Collect stream
        audio_chunks = []
        async for chunk in audio_stream:
            audio_chunks.append(chunk)
        
        # Concatenate
        audio = np.concatenate(audio_chunks)
        
        # Process
        processed_audio, metadata = orchestrator.process_complete_pipeline(
            audio=audio,
            mode=config.get('mode', 'maximum'),
            **config.get('kwargs', {}),
        )
        
        return processed_audio, metadata






