"""
Universal Control Interface
Single interface to control everything - all systems, all domains, all dimensions, all time, all reality.
"""

from .control.master_control import UniversalControlInterface
from .monitoring.state_monitor import UniversalStateMonitor
from .orchestration.unified_orchestrator import UniversalOrchestrator
from .prediction.universal_predictor import UniversalPredictionEngine

__all__ = [
    "UniversalControlInterface",
    "UniversalStateMonitor",
    "UniversalOrchestrator",
    "UniversalPredictionEngine",
]




