"""
FastAPI Dashboard - Main Routes
Real-time monitoring dashboard for AuroraMaximus.
"""

from fastapi import APIRouter, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request
from typing import List, Dict, Any
import json
import logging
from datetime import datetime

from modules.analytics.quality_analytics import QualityAnalytics
from modules.monitoring.advanced_metrics import AdvancedMetricsCollector
from ingestion.database import get_db

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/dashboard", tags=["dashboard"])
templates = Jinja2Templates(directory="dashboard/templates")

# Global instances
ANALYTICS = QualityAnalytics()
METRICS = AdvancedMetricsCollector()

# WebSocket connections
active_connections: List[WebSocket] = []


@router.get("/", response_class=HTMLResponse)
async def dashboard_home(request: Request):
    """Main dashboard page"""
    return templates.TemplateResponse("dashboard.html", {"request": request})


@router.get("/api/status")
async def get_system_status():
    """Get current system status"""
    try:
        status = {
            "timestamp": datetime.now().isoformat(),
            "processing": {
                "active_jobs": METRICS.get_active_job_count(),
                "queued_jobs": METRICS.get_queued_job_count(),
                "completed_today": METRICS.get_completed_count_today(),
            },
            "quality": {
                "average_score": METRICS.get_average_quality_score(),
                "trend": METRICS.get_quality_trend(),
            },
            "performance": {
                "avg_processing_time": METRICS.get_avg_processing_time(),
                "p95_processing_time": METRICS.get_p95_processing_time(),
            }
        }
        return JSONResponse(content=status)
    except Exception as e:
        logger.error(f"Error getting system status: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/api/jobs")
async def get_jobs(limit: int = 50, status: str = None):
    """Get recent processing jobs"""
    try:
        db = next(get_db())
        query = "SELECT * FROM processing_jobs ORDER BY created_at DESC LIMIT %s"
        params = [limit]
        
        if status:
            query = query.replace("LIMIT", "WHERE status = %s LIMIT")
            params = [status, limit]
        
        # Execute query (placeholder - implement actual DB query)
        jobs = []  # TODO: Implement actual database query
        
        return JSONResponse(content={"jobs": jobs})
    except Exception as e:
        logger.error(f"Error getting jobs: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/api/abx-results")
async def get_abx_results(limit: int = 100):
    """Get AB/X test results"""
    try:
        # TODO: Load from AB/X CSV or database
        results = []
        return JSONResponse(content={"results": results})
    except Exception as e:
        logger.error(f"Error getting AB/X results: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for real-time updates"""
    await websocket.accept()
    active_connections.append(websocket)
    
    try:
        while True:
            # Send periodic updates
            data = {
                "timestamp": datetime.now().isoformat(),
                "metrics": {
                    "active_jobs": METRICS.get_active_job_count(),
                    "quality_score": METRICS.get_average_quality_score(),
                }
            }
            await websocket.send_json(data)
            
            # Wait for next update (1 second)
            import asyncio
            await asyncio.sleep(1.0)
            
    except WebSocketDisconnect:
        active_connections.remove(websocket)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
        if websocket in active_connections:
            active_connections.remove(websocket)


async def broadcast_update(data: Dict[str, Any]):
    """Broadcast update to all connected WebSocket clients"""
    disconnected = []
    for connection in active_connections:
        try:
            await connection.send_json(data)
        except Exception:
            disconnected.append(connection)
    
    # Remove disconnected clients
    for conn in disconnected:
        if conn in active_connections:
            active_connections.remove(conn)



