"""
Module 1.23: JSON Audit Logs
Full traceability
"""

import json
from typing import Dict, Any
from datetime import datetime


class JSONAuditLogger:
    """Log all decisions in JSON format"""
    
    def log(
        self,
        event: str,
        data: Dict[str, Any],
    ) -> str:
        """Log event as JSON"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'event': event,
            'data': data,
        }
        return json.dumps(log_entry, indent=2)







