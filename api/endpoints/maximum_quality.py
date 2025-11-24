"""
REST API Endpoints for Maximum Quality Processing
Exposes maximum enhancement capabilities via REST API.
"""

from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from typing import Optional, Dict
import numpy as np
import soundfile as sf
import io

from dsp.sound_quality.maximum_enhancement_engine import MaximumEnhancementEngine
from modules.integration.maximum_quality_orchestrator import MaximumQualityOrchestrator

router = APIRouter(prefix="/maximum-quality", tags=["maximum-quality"])

# Initialize engines
MAX_ENGINE = MaximumEnhancementEngine(sr=44100, enable_all_enhancements=True)
ORCHESTRATOR = MaximumQualityOrchestrator(sr=44100, enable_maximum_enhancements=True)


@router.post("/process")
async def process_maximum_quality(
    audio_file: UploadFile = File(...),
    mode: str = "maximum",
    enable_phases: Optional[str] = None,
):
    """
    Process audio with all maximum quality enhancements.
    
    Args:
        audio_file: Audio file to process
        mode: Processing mode ("fast", "balanced", "maximum")
        enable_phases: Comma-separated list of phases to enable (e.g., "1,2,3")
        
    Returns:
        Processed audio file and processing report
    """
    try:
        # Read audio file
        audio_bytes = await audio_file.read()
        audio, sr = sf.read(io.BytesIO(audio_bytes))
        
        # Ensure correct sample rate
        if sr != 44100:
            # Resample if needed (simplified - would use proper resampling)
            audio = audio.astype(np.float32)
        else:
            audio = audio.astype(np.float32)
        
        # Configure phases if specified
        enhancement_config = None
        if enable_phases:
            phases = [int(p.strip()) for p in enable_phases.split(",")]
            enhancement_config = {
                f"phase{i}": i in phases for i in range(1, 8)
            }
            MAX_ENGINE.config = enhancement_config
        
        # Process
        processed, report = MAX_ENGINE.process_maximum_quality(
            audio,
            mode=mode,
        )
        
        # Save processed audio
        output_buffer = io.BytesIO()
        sf.write(output_buffer, processed, 44100, format="WAV")
        output_buffer.seek(0)
        
        return JSONResponse({
            "status": "success",
            "report": report,
            "audio_url": "/download/processed.wav",  # Would be actual URL in production
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/process-complete")
async def process_complete_pipeline(
    audio_file: UploadFile = File(...),
    mode: str = "maximum",
):
    """
    Process audio through complete maximum quality pipeline.
    
    Args:
        audio_file: Audio file to process
        mode: Processing mode ("fast", "balanced", "maximum")
        
    Returns:
        Processed audio and complete report
    """
    try:
        # Read audio file
        audio_bytes = await audio_file.read()
        audio, sr = sf.read(io.BytesIO(audio_bytes))
        audio = audio.astype(np.float32)
        
        # Process through complete pipeline
        processed, report = ORCHESTRATOR.process_complete_pipeline(
            audio,
            mode=mode,
        )
        
        # Save processed audio
        output_buffer = io.BytesIO()
        sf.write(output_buffer, processed, 44100, format="WAV")
        output_buffer.seek(0)
        
        return JSONResponse({
            "status": "success",
            "report": report,
            "quality_score": report["final_metrics"]["overall_quality_score"],
            "quality_level": report["final_metrics"]["quality_level"],
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/capabilities")
async def get_capabilities():
    """Get maximum quality enhancement capabilities."""
    capabilities = MAX_ENGINE.get_enhancement_capabilities()
    system_capabilities = ORCHESTRATOR.get_system_capabilities()
    
    return JSONResponse({
        "maximum_enhancements": capabilities,
        "system_capabilities": system_capabilities,
    })


@router.post("/analyze")
async def analyze_audio_quality(
    audio_file: UploadFile = File(...),
):
    """
    Analyze audio quality without processing.
    
    Args:
        audio_file: Audio file to analyze
        
    Returns:
        Quality analysis report
    """
    try:
        # Read audio file
        audio_bytes = await audio_file.read()
        audio, sr = sf.read(io.BytesIO(audio_bytes))
        audio = audio.astype(np.float32)
        
        # Analyze
        analysis = ORCHESTRATOR._analyze_input(audio)
        
        # Additional analysis
        phase_coherence = MAX_ENGINE.multidim_phase.analyze_coherence(audio)
        temporal_coherence = MAX_ENGINE.sacred_temporal.analyze_coherence(audio)
        
        return JSONResponse({
            "input_analysis": analysis,
            "phase_coherence": phase_coherence,
            "temporal_coherence": temporal_coherence,
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))








