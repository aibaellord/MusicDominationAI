"""
Analytics API Endpoints
REST API endpoints for quality analytics and reporting.
"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from typing import Optional
import json

from modules.analytics.quality_analytics import QualityAnalytics
from modules.monitoring.advanced_metrics import AdvancedMetricsCollector

router = APIRouter(prefix="/analytics", tags=["analytics"])

# Global instances
ANALYTICS = QualityAnalytics()
METRICS = AdvancedMetricsCollector()


@router.get("/quality-trends")
async def get_quality_trends(window_size: int = 100):
    """
    Get quality trends analysis.
    
    Args:
        window_size: Window size for trend analysis
        
    Returns:
        Quality trends
    """
    try:
        trends = ANALYTICS.analyze_quality_trends(
            METRICS.metrics_history,
            window_size=window_size,
        )
        return JSONResponse(trends)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/quality-report")
async def get_quality_report(output_path: Optional[str] = None):
    """
    Generate comprehensive quality report.
    
    Args:
        output_path: Optional path to save report
        
    Returns:
        Quality report
    """
    try:
        report = ANALYTICS.generate_quality_report(
            METRICS.metrics_history,
            output_path=output_path,
        )
        return JSONResponse(report)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/performance-summary")
async def get_performance_summary():
    """Get performance summary."""
    try:
        summary = METRICS.get_performance_summary()
        return JSONResponse(summary)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/quality-summary")
async def get_quality_summary():
    """Get quality summary."""
    try:
        summary = METRICS.get_quality_summary()
        return JSONResponse(summary)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/comprehensive-report")
async def get_comprehensive_report():
    """Get comprehensive monitoring report."""
    try:
        report = METRICS.get_comprehensive_report()
        return JSONResponse(report)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))








