"""
API Endpoints
FastAPI endpoints for REST API.
"""

from typing import Dict, List, Optional, Any
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from .rest_api import UltimateSystemAPI
from ..master_integration import MasterIntegration

app = FastAPI(title="Ultimate System API", version="1.0.0")

# Initialize master and API
master = MasterIntegration()
api = UltimateSystemAPI(master)


class CommandRequest(BaseModel):
    """Command request model"""
    command: str
    parameters: Dict[str, Any]
    systems: Optional[List[str]] = None


class SynergyRequest(BaseModel):
    """Synergy request model"""
    system_a: str
    system_b: str
    synergy_type: str = "amplification"


@app.post("/api/v1/execute")
async def execute_command(request: CommandRequest):
    """Execute command endpoint"""
    try:
        result = await api.execute_command(
            command=request.command,
            parameters=request.parameters,
            systems=request.systems
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/status")
async def get_status():
    """Get system status endpoint"""
    try:
        result = await api.get_status()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/systems")
async def list_systems():
    """List systems endpoint"""
    try:
        result = await api.list_systems()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/v1/synergy")
async def create_synergy(request: SynergyRequest):
    """Create synergy connection endpoint"""
    try:
        result = await api.create_synergy(
            system_a=request.system_a,
            system_b=request.system_b,
            synergy_type=request.synergy_type
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/v1/analytics")
async def get_analytics(system: Optional[str] = None):
    """Get analytics endpoint"""
    try:
        result = await api.get_analytics(system=system)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "system": "ultimate"}




