"""
Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }



Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }





Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }



Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }






Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }



Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }





Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }



Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }






Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }



Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }





Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }



Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }






Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }



Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }





Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }



Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }


Log Aggregation
Centralized logging with ELK/Loki integration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import json
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(Enum):
    """Log levels"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogAggregation:
    """
    Centralized Log Aggregation System.
    
    Capabilities:
    - Structured logging with correlation IDs
    - Log aggregation (ELK/Loki compatible)
    - Log search and filtering
    - Real-time log streaming
    - Log retention policies
    """
    
    def __init__(self):
        """Initialize Log Aggregation"""
        self.logs: List[Dict[str, Any]] = []
        self.correlation_ids: Dict[str, List[str]] = {}
        self.max_logs = 100000  # Keep last 100k logs in memory
        
        # Setup structured logging
        self._setup_logging()
        
        logger.info("Log Aggregation initialized")
    
    def _setup_logging(self):
        """Setup structured logging"""
        # Configure JSON formatter
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '{"timestamp": "%(asctime)s", "level": "%(levelname)s", "system": "%(name)s", "message": "%(message)s", "correlation_id": "%(correlation_id)s"}'
        )
        handler.setFormatter(formatter)
        
        root_logger = logging.getLogger()
        root_logger.addHandler(handler)
        root_logger.setLevel(logging.INFO)
    
    def log(
        self,
        level: LogLevel,
        message: str,
        system: str,
        correlation_id: Optional[str] = None,
        extra: Optional[Dict[str, Any]] = None
    ):
        """Log a message"""
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "level": level.value,
            "system": system,
            "message": message,
            "correlation_id": correlation_id,
            "extra": extra or {}
        }
        
        self.logs.append(log_entry)
        
        # Track correlation IDs
        if correlation_id:
            if correlation_id not in self.correlation_ids:
                self.correlation_ids[correlation_id] = []
            self.correlation_ids[correlation_id].append(len(self.logs) - 1)
        
        # Maintain log size
        if len(self.logs) > self.max_logs:
            self.logs = self.logs[-self.max_logs:]
        
        # Also log to standard logger
        logger_method = getattr(logging.getLogger(system), level.value.lower())
        logger_method(message, extra={"correlation_id": correlation_id, **(extra or {})})
    
    def search_logs(
        self,
        system: Optional[str] = None,
        level: Optional[LogLevel] = None,
        correlation_id: Optional[str] = None,
        start_time: Optional[datetime] = None,
        end_time: Optional[datetime] = None,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Search logs"""
        results = self.logs.copy()
        
        # Filter by system
        if system:
            results = [log for log in results if log["system"] == system]
        
        # Filter by level
        if level:
            results = [log for log in results if log["level"] == level.value]
        
        # Filter by correlation ID
        if correlation_id:
            indices = self.correlation_ids.get(correlation_id, [])
            results = [self.logs[i] for i in indices if i < len(self.logs)]
        
        # Filter by time range
        if start_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) >= start_time
            ]
        
        if end_time:
            results = [
                log for log in results
                if datetime.fromisoformat(log["timestamp"]) <= end_time
            ]
        
        # Sort by timestamp (newest first)
        results.sort(key=lambda x: x["timestamp"], reverse=True)
        
        return results[:limit]
    
    def get_correlation_trace(self, correlation_id: str) -> List[Dict[str, Any]]:
        """Get all logs for a correlation ID"""
        indices = self.correlation_ids.get(correlation_id, [])
        return [self.logs[i] for i in indices if i < len(self.logs)]
    
    def export_logs(
        self,
        format: str = "json",
        filters: Optional[Dict[str, Any]] = None
    ) -> str:
        """Export logs"""
        logs = self.search_logs(**(filters or {}))
        
        if format == "json":
            return json.dumps(logs, indent=2)
        elif format == "csv":
            # Convert to CSV
            import csv
            import io
            output = io.StringIO()
            if logs:
                writer = csv.DictWriter(output, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)
            return output.getvalue()
        
        return str(logs)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get log statistics"""
        levels = {}
        systems = {}
        
        for log in self.logs:
            level = log["level"]
            system = log["system"]
            
            levels[level] = levels.get(level, 0) + 1
            systems[system] = systems.get(system, 0) + 1
        
        return {
            "total_logs": len(self.logs),
            "by_level": levels,
            "by_system": systems,
            "correlation_ids": len(self.correlation_ids)
        }









