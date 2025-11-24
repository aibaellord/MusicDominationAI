"""
Database utilities for AuroraMaximus
Handles database connections and common operations
"""

import os
from typing import Optional, Dict, Any
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, Session
from contextlib import contextmanager
import logging

logger = logging.getLogger(__name__)

# Database URL from environment
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://aurora:aurora_pass@localhost:5432/aurora_db"
)

# Create engine
engine = create_engine(
    DATABASE_URL,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,
    echo=False
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@contextmanager
def get_db():
    """Get database session context manager"""
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

def create_take_record(
    take_id: str,
    filename: str,
    file_path: str,
    file_size: int,
    project_id: Optional[str] = None
):
    """Create a take record in the database"""
    with get_db() as db:
        db.execute(
            text("""
                INSERT INTO takes (id, filename, file_path, file_size, status)
                VALUES (:id, :filename, :file_path, :file_size, 'uploaded')
            """),
            {
                "id": take_id,
                "filename": filename,
                "file_path": file_path,
                "file_size": file_size
            }
        )

def update_take_status(take_id: str, status: str, **kwargs):
    """Update take status and optional fields"""
    updates = {"status": status, **kwargs}
    set_clause = ", ".join([f"{k} = :{k}" for k in updates.keys()])
    
    with get_db() as db:
        db.execute(
            text(f"UPDATE takes SET {set_clause} WHERE id = :take_id"),
            {"take_id": take_id, **updates}
        )

def create_processing_job(
    job_id: str,
    project_id: Optional[str],
    job_type: str,
    status: str,
    parameters: Optional[Dict[str, Any]] = None,
    result_path: Optional[str] = None,
    error_message: Optional[str] = None
):
    """Create or update a processing job record"""
    import json
    
    with get_db() as db:
        # Check if job exists
        result = db.execute(
            text("SELECT id FROM processing_jobs WHERE id = :job_id"),
            {"job_id": job_id}
        ).fetchone()
        
        if result:
            # Update existing job
            updates = {"status": status}
            if result_path:
                updates["result_path"] = result_path
            if error_message:
                updates["error_message"] = error_message
            
            set_clause = ", ".join([f"{k} = :{k}" for k in updates.keys()])
            if status == "completed":
                set_clause += ", completed_at = CURRENT_TIMESTAMP"
            
            db.execute(
                text(f"UPDATE processing_jobs SET {set_clause} WHERE id = :job_id"),
                {"job_id": job_id, **updates}
            )
        else:
            # Create new job
            db.execute(
                text("""
                    INSERT INTO processing_jobs 
                    (id, project_id, job_type, status, parameters, result_path, error_message)
                    VALUES (:id, :project_id, :job_type, :status, :parameters, :result_path, :error_message)
                """),
                {
                    "id": job_id,
                    "project_id": project_id,
                    "job_type": job_type,
                    "status": status,
                    "parameters": json.dumps(parameters) if parameters else None,
                    "result_path": result_path,
                    "error_message": error_message
                }
            )

def get_job(job_id: str) -> Optional[Dict[str, Any]]:
    """Fetch a processing job by ID."""
    with get_db() as db:
        res = db.execute(
            text("SELECT id, project_id, job_type, status, parameters, result_path, error_message, created_at, completed_at FROM processing_jobs WHERE id = :job_id"),
            {"job_id": job_id}
        ).fetchone()
        if not res:
            return None
        # SQLAlchemy Row -> dict
        cols = ["id", "project_id", "job_type", "status", "parameters", "result_path", "error_message", "created_at", "completed_at"]
        row = {k: res[i] for i, k in enumerate(cols)}
        return row

