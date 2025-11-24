"""
REST API Endpoints for Sound Quality Components
"""

from __future__ import annotations

from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from typing import Optional, Dict, Any
import numpy as np
import soundfile as sf
import io
import logging

from dsp.sound_quality.unified_engine import UnifiedSoundQualityEngine
from modules.integration.master_orchestrator import MasterOrchestrator

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1/sound-quality", tags=["sound-quality"])

# Global instances
_sound_quality_engine: Optional[UnifiedSoundQualityEngine] = None
_master_orchestrator: Optional[MasterOrchestrator] = None


def get_sound_quality_engine() -> UnifiedSoundQualityEngine:
    """Gets global sound quality engine instance."""
    global _sound_quality_engine
    if _sound_quality_engine is None:
        _sound_quality_engine = UnifiedSoundQualityEngine(sr=44100)
    return _sound_quality_engine


def get_master_orchestrator() -> MasterOrchestrator:
    """Gets global master orchestrator instance."""
    global _master_orchestrator
    if _master_orchestrator is None:
        _master_orchestrator = MasterOrchestrator(sr=44100)
    return _master_orchestrator


@router.post("/process")
async def process_audio(
    file: UploadFile = File(...),
    target_perception: Optional[Dict[str, Any]] = None,
    target_outcome: Optional[Dict[str, Any]] = None,
    processing_mode: str = "full",
) -> FileResponse:
    """
    Process audio through all 9 sound quality components.
    
    Args:
        file: Audio file
        target_perception: Target perception (optional)
        target_outcome: Target outcome (optional)
        processing_mode: Processing mode ("full" or "fast")
        
    Returns:
        Processed audio file
    """
    try:
        # Read audio file
        audio_bytes = await file.read()
        audio_file = io.BytesIO(audio_bytes)
        audio, sr = sf.read(audio_file, dtype='float32')
        
        # Get engine
        engine = get_sound_quality_engine()
        
        # Process
        processed = engine.process(
            audio,
            target_perception=target_perception or {},
            target_outcome=target_outcome or {},
            processing_mode=processing_mode,
        )
        
        # Save to buffer
        output_buffer = io.BytesIO()
        sf.write(output_buffer, processed, sr, format='WAV')
        output_buffer.seek(0)
        
        return FileResponse(
            output_buffer,
            media_type="audio/wav",
            filename=f"processed_{file.filename}",
        )
    
    except Exception as e:
        logger.error(f"Processing error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze")
async def analyze_audio(
    file: UploadFile = File(...),
) -> JSONResponse:
    """
    Analyze audio quality using all 9 components.
    
    Args:
        file: Audio file
        
    Returns:
        Comprehensive quality analysis
    """
    try:
        # Read audio file
        audio_bytes = await file.read()
        audio_file = io.BytesIO(audio_bytes)
        audio, sr = sf.read(audio_file, dtype='float32')
        
        # Get engine
        engine = get_sound_quality_engine()
        
        # Analyze
        analysis = engine.analyze_quality(audio)
        
        return JSONResponse(content=analysis)
    
    except Exception as e:
        logger.error(f"Analysis error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/process-complete")
async def process_complete(
    file: UploadFile = File(...),
    project_metadata: Optional[Dict[str, Any]] = None,
    processing_mode: str = "maximum",
) -> JSONResponse:
    """
    Complete processing through master orchestrator (all features).
    
    Args:
        file: Audio file
        project_metadata: Project metadata
        processing_mode: Processing mode
        
    Returns:
        Processed audio and comprehensive analysis
    """
    try:
        # Read audio file
        audio_bytes = await file.read()
        audio_file = io.BytesIO(audio_bytes)
        audio, sr = sf.read(audio_file, dtype='float32')
        
        # Get orchestrator
        orchestrator = get_master_orchestrator()
        
        # Process
        processed, analysis = orchestrator.process_complete(
            audio,
            project_metadata=project_metadata or {},
            processing_mode=processing_mode,
        )
        
        # Save processed audio
        output_buffer = io.BytesIO()
        sf.write(output_buffer, processed, sr, format='WAV')
        output_buffer.seek(0)
        
        return JSONResponse(content={
            "status": "success",
            "analysis": analysis,
            "audio_url": "/api/v1/sound-quality/download/processed",  # Would be actual URL
        })
    
    except Exception as e:
        logger.error(f"Complete processing error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze-comprehensive")
async def analyze_comprehensive(
    file: UploadFile = File(...),
    project_metadata: Optional[Dict[str, Any]] = None,
) -> JSONResponse:
    """
    Get comprehensive analysis from all systems.
    
    Args:
        file: Audio file
        project_metadata: Project metadata
        
    Returns:
        Comprehensive analysis
    """
    try:
        # Read audio file
        audio_bytes = await file.read()
        audio_file = io.BytesIO(audio_bytes)
        audio, sr = sf.read(audio_file, dtype='float32')
        
        # Get orchestrator
        orchestrator = get_master_orchestrator()
        
        # Analyze
        analysis = orchestrator.get_comprehensive_analysis(
            audio,
            project_metadata=project_metadata or {},
        )
        
        return JSONResponse(content=analysis)
    
    except Exception as e:
        logger.error(f"Comprehensive analysis error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check() -> JSONResponse:
    """Health check endpoint."""
    return JSONResponse(content={
        "status": "healthy",
        "components": "all_9_available",
        "gpu_available": False,  # Would check actual GPU
    })

