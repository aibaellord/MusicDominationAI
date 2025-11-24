"""
AuroraMaximus Celery Tasks
Asynchronous processing tasks for audio ingestion, optimization, and mastering
"""

from celery import Celery, Task
from celery.signals import task_prerun, task_postrun
import os
import traceback
import logging
from typing import List, Dict, Any, Optional

from ai.feature_extraction import preprocess_and_extract
from ai.utils import save_features_hdf5, load_features_hdf5
from ai.recursive_optimizer import optimize as recursive_optimize
from modules.mastersmith.service import master_audio
from ingestion.database import update_take_status, create_processing_job

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Celery configuration
REDIS_BROKER = os.getenv("REDIS_URL", "redis://localhost:6379/0")
celery = Celery(
    "aurora_ingest",
    broker=REDIS_BROKER,
    backend=REDIS_BROKER,
    include=['ingestion.tasks']
)

celery.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_track_started=True,
    task_time_limit=3600,  # 1 hour max per task
    task_soft_time_limit=3300,  # 55 minutes soft limit
    worker_prefetch_multiplier=1,
    worker_max_tasks_per_child=1000,
)

# Task signals for monitoring
@task_prerun.connect
def task_prerun_handler(sender=None, task_id=None, task=None, args=None, kwargs=None, **kwds):
    logger.info(f"Task {task_id} ({task.name}) starting")

@task_postrun.connect
def task_postrun_handler(sender=None, task_id=None, task=None, args=None, kwargs=None, retval=None, state=None, **kwds):
    logger.info(f"Task {task_id} ({task.name}) finished with state: {state}")

@celery.task(bind=True, acks_late=True, max_retries=3)
def enqueue_ingest(self, take_id: str, path: str):
    """
    Process an ingested audio file:
    1. Extract features
    2. Run quality assessment
    3. Run emotion detection
    4. Save features to HDF5
    """
    logger.info(f"[ingest] Processing {take_id} -> {path}")
    
    try:
        # Update status to processing
        update_take_status(take_id, "processing")
        
        # Extract features and run AI models
        features = preprocess_and_extract(path, take_id)
        
        # Save features to HDF5
        save_features_hdf5(take_id, features)
        
        # Update status to completed
        update_take_status(take_id, "completed")
        
        logger.info(f"[ingest] Completed {take_id}")
        
        return {
            "take_id": take_id,
            "status": "completed",
            "quality_score": features.get("quality_score"),
            "emotion_seed": features.get("emotion_seed")
        }
    
    except Exception as e:
        logger.error(f"[ingest] Error processing {take_id}: {str(e)}")
        logger.error(traceback.format_exc())
        
        # Update status to failed
        update_take_status(take_id, "failed")
        
        # Retry with exponential backoff
        raise self.retry(exc=e, countdown=min(300, 10 * (2 ** self.request.retries)))

@celery.task(bind=True, acks_late=True, max_retries=2)
def enqueue_optimization(
    self,
    job_id: str,
    project_id: str,
    take_ids: List[str],
    target_emotion: List[float],
    max_iterations: int = 250,
    parallel_workers: int = 8
):
    """
    Run recursive optimization to find optimal mix/master parameters.
    
    Uses Bayesian optimization with surrogate models to explore
    high-dimensional parameter space efficiently.
    """
    logger.info(f"[optimize] Starting optimization job {job_id} for project {project_id}")
    
    try:
        # Create processing job record
        create_processing_job(
            job_id=job_id,
            project_id=project_id,
            job_type="optimization",
            status="processing",
            parameters={
                "take_ids": take_ids,
                "target_emotion": target_emotion,
                "max_iterations": max_iterations,
                "parallel_workers": parallel_workers
            }
        )
        
        # Load features for all takes
        take_features = {}
        for take_id in take_ids:
            try:
                take_features[take_id] = load_features_hdf5(take_id)
            except FileNotFoundError:
                logger.warning(f"Features not found for take {take_id}, skipping")
                continue
        
        if not take_features:
            raise ValueError("No valid takes found for optimization")
        
        # Run recursive optimization
        best_config, best_score, trace = recursive_optimize(
            take_features=take_features,
            target_emotion=target_emotion,
            max_iters=max_iterations,
            parallel=parallel_workers
        )
        
        # Save optimization results
        result_path = f"data/results/{job_id}_optimized.json"
        os.makedirs(os.path.dirname(result_path), exist_ok=True)
        
        import json
        with open(result_path, 'w') as f:
            json.dump({
                "job_id": job_id,
                "best_config": best_config,
                "best_score": best_score,
                "iterations": max_iterations,
                "trace": trace[:500]  # cap size
            }, f, indent=2)
        
        # Update job status
        create_processing_job(
            job_id=job_id,
            project_id=project_id,
            job_type="optimization",
            status="completed",
            result_path=result_path
        )
        
        logger.info(f"[optimize] Completed job {job_id} with score {best_score:.4f}")
        
        return {
            "job_id": job_id,
            "status": "completed",
            "best_score": float(best_score),
            "best_config": best_config
        }
    
    except Exception as e:
        logger.error(f"[optimize] Error in job {job_id}: {str(e)}")
        logger.error(traceback.format_exc())
        
        create_processing_job(
            job_id=job_id,
            project_id=project_id,
            job_type="optimization",
            status="failed",
            error_message=str(e)
        )
        
        raise self.retry(exc=e, countdown=60)

@celery.task(bind=True, acks_late=True, max_retries=2)
def enqueue_mastering(
    self,
    job_id: str,
    project_id: str,
    audio_path: str,
    target_format: str = "wav",
    target_lufs: float = -14.0,
    device_profile: Optional[str] = None
):
    """
    Master optimized audio with device-specific settings and psychoacoustic optimization.
    """
    logger.info(f"[master] Starting mastering job {job_id}")
    
    try:
        create_processing_job(
            job_id=job_id,
            project_id=project_id,
            job_type="mastering",
            status="processing",
            parameters={
                "audio_path": audio_path,
                "target_format": target_format,
                "target_lufs": target_lufs,
                "device_profile": device_profile
            }
        )
        
        # Run mastering
        output_path = master_audio(
            input_path=audio_path,
            output_format=target_format,
            target_lufs=target_lufs,
            device_profile=device_profile
        )
        
        create_processing_job(
            job_id=job_id,
            project_id=project_id,
            job_type="mastering",
            status="completed",
            result_path=output_path
        )
        
        logger.info(f"[master] Completed job {job_id}, output: {output_path}")
        
        return {
            "job_id": job_id,
            "status": "completed",
            "output_path": output_path
        }
    
    except Exception as e:
        logger.error(f"[master] Error in job {job_id}: {str(e)}")
        logger.error(traceback.format_exc())
        
        create_processing_job(
            job_id=job_id,
            project_id=project_id,
            job_type="mastering",
            status="failed",
            error_message=str(e)
        )
        
        raise self.retry(exc=e, countdown=60)

@celery.task
def health_check():
    """Health check task for monitoring"""
    return {"status": "ok", "timestamp": os.popen("date").read().strip()}

