"""
360-Module System Orchestrator
Unified orchestrator for all 360 modules across 12 categories
"""

from __future__ import annotations

from typing import Dict, Optional, Tuple, Any
import numpy as np
import logging

# Import all 360 module systems
from modules.takemaster360.service import TakeMaster360
from modules.emotionforge360.service import EmotionForge360
from modules.mixoracle360.service import MixOracle360
from modules.mastersmith360.service import MasterSmith360
from modules.beatagent360.service import BeatAgent360
from modules.onetap360.service import OneTapProducer360
from modules.agentframework360.service import AgentFramework360
from modules.personalization360.service import Personalization360
from modules.neural_synthesis360.service import NeuralSynthesis360
from modules.analytics360.service import Analytics360
from modules.marketplace360.service import Marketplace360
from modules.infrastructure360.service import Infrastructure360

logger = logging.getLogger(__name__)


class System360Orchestrator:
    """
    Complete 360-module system orchestrator.
    Integrates all 12 mega-categories (360 modules total).
    """
    
    def __init__(self, sr: int = 44100):
        self.sr = sr
        
        # Initialize all category systems
        self.takemaster360 = TakeMaster360(sr=sr)
        self.emotionforge360 = EmotionForge360(sr=sr)
        self.mixoracle360 = MixOracle360(sr=sr)
        self.mastersmith360 = MasterSmith360(sr=sr)
        self.beatagent360 = BeatAgent360(sr=sr)
        self.onetap360 = OneTapProducer360(sr=sr)
        self.agentframework360 = AgentFramework360(sr=sr)
        self.personalization360 = Personalization360(sr=sr)
        self.neural_synthesis360 = NeuralSynthesis360(sr=sr)
        self.analytics360 = Analytics360()
        self.marketplace360 = Marketplace360()
        self.infrastructure360 = Infrastructure360()
        
        logger.info("System360Orchestrator initialized with all 12 categories")
    
    def process_complete_pipeline(
        self,
        audio: Optional[np.ndarray] = None,
        take_files: Optional[list[str]] = None,
        mode: str = "maximum",
        target_emotion: Optional[np.ndarray] = None,
        **kwargs,
    ) -> Tuple[np.ndarray, Dict[str, Any]]:
        """
        Process through complete 360-module pipeline.
        
        Args:
            audio: Input audio (if single file)
            take_files: List of take files (if multi-take)
            mode: Processing mode
            target_emotion: Target emotion vector
            **kwargs: Additional parameters
            
        Returns:
            (processed_audio, complete_metadata)
        """
        metadata = {
            'mode': mode,
            'pipeline': '360-module-system',
            'categories_used': [],
        }
        
        # Step 1: TakeMaster360 (if multi-take)
        if take_files:
            comped_audio, take_metadata = self.takemaster360.process_takes(
                take_files,
                mode=mode,
                target_emotion=target_emotion,
            )
            audio = comped_audio
            metadata['takemaster360'] = take_metadata
            metadata['categories_used'].append('TakeMaster360')
        
        if audio is None:
            raise ValueError("No audio provided")
        
        # Step 2: EmotionForge360 (if emotion target provided)
        if target_emotion is not None:
            audio, emotion_metadata = self.emotionforge360.process_emotion(
                audio,
                target_emotion,
                mode=mode,
            )
            metadata['emotionforge360'] = emotion_metadata
            metadata['categories_used'].append('EmotionForge360')
        
        # Step 3: MixOracle360 (if stems provided)
        if 'stems' in kwargs:
            stems = kwargs['stems']
            audio, mix_metadata = self.mixoracle360.mix(
                stems,
                mode=mode,
            )
            metadata['mixoracle360'] = mix_metadata
            metadata['categories_used'].append('MixOracle360')
        
        # Step 4: MasterSmith360
        audio, master_metadata = self.mastersmith360.master(
            audio,
            target_lufs=kwargs.get('target_lufs', -14.0),
            device_profile=kwargs.get('device_profile'),
        )
        metadata['mastersmith360'] = master_metadata
        metadata['categories_used'].append('MasterSmith360')
        
        logger.info(f"360-module pipeline complete: {len(metadata['categories_used'])} categories used")
        
        return audio.astype(np.float32), metadata

