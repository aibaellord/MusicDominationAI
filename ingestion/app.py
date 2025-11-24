"""
AuroraMaximus FastAPI Application
Main API endpoint for audio ingestion and processing orchestration
"""

from fastapi import FastAPI, File, UploadFile, HTTPException, BackgroundTasks, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
import uuid
import os
import aiofiles
import logging
from datetime import datetime

from ingestion.tasks import enqueue_ingest, enqueue_optimization, enqueue_mastering
from ingestion.security import rate_limit, validate_audio_file, sanitize_filename, get_client_ip
from ai.context_aware import ProcessingRecommender
from ai.adaptive_learning import UserPreferenceLearner
from modules.automix.service import AutoMixer
from modules.analytics.reports import ProcessingReport
from functools import lru_cache
import json
from ai.utils import load_features_hdf5
from ingestion.database import get_db, create_take_record, update_take_status, get_job

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Configuration
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, "data", "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# MinIO configuration
MINIO_ENDPOINT = os.getenv("MINIO_ENDPOINT", "localhost:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY", "minioadmin")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY", "minioadmin")
MINIO_BUCKET = os.getenv("MINIO_BUCKET", "aurora-audio")

@lru_cache(maxsize=1)
def get_minio_client():
    try:
        from minio import Minio
        secure = False if ("localhost" in MINIO_ENDPOINT or "minio" in MINIO_ENDPOINT) else True
        client = Minio(MINIO_ENDPOINT, access_key=MINIO_ACCESS_KEY, secret_key=MINIO_SECRET_KEY, secure=secure)
        if not client.bucket_exists(MINIO_BUCKET):
            client.make_bucket(MINIO_BUCKET)
        return client
    except Exception as e:
        logger.warning(f"MinIO client not available: {e}")
        return None

# Initialize FastAPI app
app = FastAPI(
    title="AuroraMaximus API",
    description="Advanced AI-Powered Music Production System",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include dashboard router
try:
    from dashboard.main import router as dashboard_router
    app.include_router(dashboard_router)
    logger.info("Dashboard router included")
except ImportError:
    logger.warning("Dashboard module not available, skipping dashboard routes")

# Request/Response Models
class IngestResponse(BaseModel):
    take_id: str
    filename: str
    status: str
    message: str

class TakeInfo(BaseModel):
    take_id: str
    filename: str
    status: str
    quality_score: Optional[float] = None
    emotion_vector: Optional[List[float]] = None
    duration: Optional[float] = None
    sample_rate: Optional[int] = None

class OptimizationRequest(BaseModel):
    project_id: str
    take_ids: List[str]
    target_emotion: Optional[List[float]] = Field(default=[0.5, 0.5, 0.5, 0.5], description="[valence, arousal, tension, clarity]")
    max_iterations: int = Field(default=250, ge=50, le=1000)
    parallel_workers: int = Field(default=8, ge=1, le=32)

class OptimizationResponse(BaseModel):
    job_id: str
    status: str
    estimated_duration_seconds: Optional[float] = None

class MasteringRequest(BaseModel):
    project_id: str
    optimized_audio_path: str
    target_format: str = Field(default="wav", pattern="^(wav|flac|mp3)$")
    target_lufs: float = Field(default=-14.0, ge=-20.0, le=-6.0)
    device_profile: Optional[str] = None

class InferenceRequest(BaseModel):
    take_ids: List[str]

class InferenceItem(BaseModel):
    take_id: str
    quality: Optional[float] = None
    emotion: Optional[List[float]] = None
    lufs: Optional[float] = None

class InferenceResponse(BaseModel):
    items: List[InferenceItem]

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "AuroraMaximus API",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0"
    }

# Prometheus metrics endpoint
@app.get("/metrics")
async def metrics():
    """Prometheus metrics endpoint"""
    from ingestion.metrics import get_metrics
    from fastapi.responses import Response
    return Response(content=get_metrics(), media_type="text/plain")

# Audio ingestion endpoint
@app.post("/ingest", response_model=IngestResponse)
@rate_limit(max_requests=50, window_seconds=60)  # 50 uploads per minute
async def ingest_file(
    request: Request,
    file: UploadFile = File(...),
    project_id: Optional[str] = None,
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    """
    Upload and ingest an audio file for processing.
    
    Supported formats: WAV, FLAC, MP3
    """
    # Sanitize filename
    safe_filename = sanitize_filename(file.filename)
    
    # Validate file extension
    ext = os.path.splitext(safe_filename)[1].lower()
    if ext not in [".wav", ".flac", ".mp3"]:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {ext}. Supported: .wav, .flac, .mp3"
        )
    
    # Read and validate file content
    content = await file.read()
    is_valid, error_msg = validate_audio_file(content, safe_filename)
    if not is_valid:
        raise HTTPException(status_code=400, detail=error_msg or "Invalid audio file")
    
    # Generate unique take ID
    take_id = str(uuid.uuid4())
    filename = f"{take_id}{ext}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    try:
        # Save uploaded file
        async with aiofiles.open(file_path, 'wb') as out_file:
            await out_file.write(content)
        
        file_size = len(content)
        logger.info(f"Ingested file: {filename} ({file_size} bytes)")
        # Upload to MinIO (best effort)
        client = get_minio_client()
        if client:
            try:
                key = f"uploads/{filename}"
                client.fput_object(MINIO_BUCKET, key, file_path)
            except Exception as e:
                logger.warning(f"MinIO upload failed: {e}")
        
        # Create database record
        await create_take_record(
            take_id=take_id,
            filename=file.filename,
            file_path=file_path,
            file_size=file_size,
            project_id=project_id
        )
        
        # Enqueue background processing
        enqueue_ingest.delay(take_id, file_path)
        
        return IngestResponse(
            take_id=take_id,
            filename=filename,
            status="queued",
            message="File uploaded successfully and queued for processing"
        )
    
    except Exception as e:
        logger.error(f"Error ingesting file: {str(e)}")
        # Clean up on error
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(status_code=500, detail=f"Error ingesting file: {str(e)}")

# Get take information
@app.get("/takes/{take_id}", response_model=TakeInfo)
async def get_take_info(take_id: str):
    """Get information about a processed take"""
    try:
        # Load features if available
        features = load_features_hdf5(take_id)
        
        return TakeInfo(
            take_id=take_id,
            filename=features.get("filename", "unknown"),
            status="processed",
            quality_score=features.get("quality_score"),
            emotion_vector=features.get("emotion_seed"),
            duration=features.get("duration"),
            sample_rate=features.get("sr")
        )
    except FileNotFoundError:
        # Check database for status
        # This would require database integration
        raise HTTPException(status_code=404, detail="Take not found or not yet processed")
    except Exception as e:
        logger.error(f"Error retrieving take info: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Start optimization job
@app.post("/optimize", response_model=OptimizationResponse)
async def start_optimization(request: OptimizationRequest):
    """
    Start an optimization job for multiple takes.
    
    Uses recursive optimization with Bayesian methods to find optimal
    mix/master parameters.
    """
    job_id = str(uuid.uuid4())
    
    try:
        # Enqueue optimization task
        enqueue_optimization.delay(
            job_id=job_id,
            project_id=request.project_id,
            take_ids=request.take_ids,
            target_emotion=request.target_emotion,
            max_iterations=request.max_iterations,
            parallel_workers=request.parallel_workers
        )
        
        # Estimate duration (rough calculation)
        estimated_duration = request.max_iterations * 0.5  # ~0.5s per iteration
        
        return OptimizationResponse(
            job_id=job_id,
            status="queued",
            estimated_duration_seconds=estimated_duration
        )
    
    except Exception as e:
        logger.error(f"Error starting optimization: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Start mastering job
@app.post("/master")
async def start_mastering(request: MasteringRequest):
    """
    Start a mastering job for optimized audio.
    
    Applies device-specific mastering, psychoacoustic optimization,
    and format conversion.
    """
    job_id = str(uuid.uuid4())
    
    try:
        enqueue_mastering.delay(
            job_id=job_id,
            project_id=request.project_id,
            audio_path=request.optimized_audio_path,
            target_format=request.target_format,
            target_lufs=request.target_lufs,
            device_profile=request.device_profile
        )
        
        return {
            "job_id": job_id,
            "status": "queued",
            "message": "Mastering job queued successfully"
        }
    
    except Exception as e:
        logger.error(f"Error starting mastering: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Batch inference (synchronous; uses cached features)
@app.post("/infer", response_model=InferenceResponse)
async def run_inference(request: InferenceRequest):
    try:
        from ai.models.take_classifier import TakeClassifier
        from ai.models.emotion_model import EmotionModel
        tc = TakeClassifier.load_default()
        em = EmotionModel.load_default()
        items: List[InferenceItem] = []
        for tid in request.take_ids:
            try:
                feats = load_features_hdf5(tid)
                q = float(tc.predict_quality(feats))
                e = em.predict_emotion(feats).tolist()
                items.append(InferenceItem(take_id=tid, quality=q, emotion=e, lufs=None))
            except FileNotFoundError:
                items.append(InferenceItem(take_id=tid))
            except Exception as ex:
                logger.warning(f"Inference failed for {tid}: {ex}")
                items.append(InferenceItem(take_id=tid))
        return InferenceResponse(items=items)
    except Exception as e:
        logger.error(f"Inference error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# List all takes
@app.get("/takes")
async def list_takes(project_id: Optional[str] = None, limit: int = 100):
    """List all takes, optionally filtered by project"""
    # This would query the database
    # Placeholder implementation
    return {
        "takes": [],
        "total": 0,
        "limit": limit
    }

# Download processed audio (presigned URL if available)
@app.get("/takes/{take_id}/download")
async def download_take(take_id: str, format: str = "wav"):
    """Download processed audio file or return presigned URL."""
    client = get_minio_client()
    if client:
        candidates = [f"results/{take_id}.{format}", f"uploads/{take_id}.{format}"]
        for key in candidates:
            try:
                client.stat_object(MINIO_BUCKET, key)
                url = client.get_presigned_url("GET", MINIO_BUCKET, key)
                return {"url": url}
            except Exception:
                continue
    # Fallback to local file streaming
    try:
        for f in os.listdir(UPLOAD_DIR):
            if f.startswith(take_id) and f.endswith(f".{format}"):
                path = os.path.join(UPLOAD_DIR, f)
                def iterfile():
                    with open(path, "rb") as fh:
                        while True:
                            data = fh.read(8192)
                            if not data:
                                break
                            yield data
                return StreamingResponse(iterfile(), media_type="application/octet-stream")
        raise HTTPException(status_code=404, detail="File not found")
    except Exception as e:
        logger.error(f"Download error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/jobs/{job_id}")
async def get_job_result(job_id: str):
    """
    Fetch a processing job and (if present) load result JSON.
    """
    job = get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    result = {"job": job}
    try:
        rp = job.get("result_path")
        if rp and os.path.exists(rp):
            with open(rp, "r") as f:
                result_json = json.load(f)
            result["result"] = result_json
    except Exception as e:
        logger.warning(f"Could not load result JSON for job {job_id}: {e}")
    return result
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

