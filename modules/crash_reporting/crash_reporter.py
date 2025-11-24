"""
Crash Reporting System
Reports crashes and errors for analysis and fixing.
"""

import json
import traceback
import sys
from typing import Dict, Optional
from datetime import datetime
from pathlib import Path


class CrashReporter:
    """System for reporting crashes and errors."""
    
    def __init__(self, report_dir: Optional[str] = None):
        self.report_dir = Path(report_dir or "crash_reports")
        self.report_dir.mkdir(exist_ok=True)
    
    def report_crash(
        self,
        error: Exception,
        context: Optional[Dict] = None,
        user_info: Optional[Dict] = None
    ) -> str:
        """
        Report a crash.
        
        Args:
            error: Exception that caused crash
            context: Additional context
            user_info: User information (optional)
            
        Returns:
            Report file path
        """
        crash_report = {
            "timestamp": datetime.now().isoformat(),
            "error_type": type(error).__name__,
            "error_message": str(error),
            "traceback": traceback.format_exc(),
            "context": context or {},
            "user_info": user_info or {},
            "system_info": self._get_system_info()
        }
        
        # Save report
        report_file = self.report_dir / f"crash_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(report_file, 'w') as f:
            json.dump(crash_report, f, indent=2)
        
        return str(report_file)
    
    def _get_system_info(self) -> Dict:
        """Get system information."""
        import platform
        import psutil
        
        return {
            "platform": platform.system(),
            "platform_version": platform.version(),
            "cpu_count": psutil.cpu_count(),
            "ram_gb": psutil.virtual_memory().total / (1024 ** 3),
            "python_version": sys.version
        }


# Global crash reporter
_crash_reporter = None


def get_crash_reporter() -> CrashReporter:
    """Get global crash reporter instance."""
    global _crash_reporter
    if _crash_reporter is None:
        _crash_reporter = CrashReporter()
    return _crash_reporter

