"""
Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast



Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast





Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast



Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast






Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast



Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast





Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast



Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast






Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast



Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast





Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast



Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast






Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast



Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast





Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast



Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast


Resource Usage Tracking
Track resource usage trends and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import psutil
from datetime import datetime, timedelta
from collections import deque

logger = logging.getLogger(__name__)


class ResourceTracking:
    """
    Resource Usage Tracking System.
    
    Capabilities:
    - Resource usage tracking (CPU, memory, disk, network)
    - Usage trends and forecasting
    - Resource alerts
    - Capacity planning data
    """
    
    def __init__(self, history_size: int = 1000):
        """Initialize Resource Tracking"""
        self.history_size = history_size
        self.cpu_history: deque = deque(maxlen=history_size)
        self.memory_history: deque = deque(maxlen=history_size)
        self.disk_history: deque = deque(maxlen=history_size)
        self.network_history: deque = deque(maxlen=history_size)
        
        logger.info("Resource Tracking initialized")
    
    def track_resources(self) -> Dict[str, Any]:
        """Track current resource usage"""
        timestamp = datetime.now()
        
        # CPU
        cpu_percent = psutil.cpu_percent(interval=1)
        cpu_count = psutil.cpu_count()
        
        # Memory
        memory = psutil.virtual_memory()
        
        # Disk
        disk = psutil.disk_usage('/')
        
        # Network
        network = psutil.net_io_counters()
        
        usage = {
            "timestamp": timestamp.isoformat(),
            "cpu": {
                "percent": cpu_percent,
                "count": cpu_count,
                "per_core": psutil.cpu_percent(interval=1, percpu=True)
            },
            "memory": {
                "total": memory.total,
                "available": memory.available,
                "used": memory.used,
                "percent": memory.percent
            },
            "disk": {
                "total": disk.total,
                "used": disk.used,
                "free": disk.free,
                "percent": (disk.used / disk.total) * 100
            },
            "network": {
                "bytes_sent": network.bytes_sent,
                "bytes_recv": network.bytes_recv,
                "packets_sent": network.packets_sent,
                "packets_recv": network.packets_recv
            }
        }
        
        # Store in history
        self.cpu_history.append((timestamp, cpu_percent))
        self.memory_history.append((timestamp, memory.percent))
        self.disk_history.append((timestamp, (disk.used / disk.total) * 100))
        
        return usage
    
    def get_usage_trends(self, hours: int = 24) -> Dict[str, Any]:
        """Get usage trends for specified hours"""
        cutoff = datetime.now() - timedelta(hours=hours)
        
        cpu_data = [(t, v) for t, v in self.cpu_history if t >= cutoff]
        memory_data = [(t, v) for t, v in self.memory_history if t >= cutoff]
        disk_data = [(t, v) for t, v in self.disk_history if t >= cutoff]
        
        return {
            "cpu": {
                "average": sum(v for _, v in cpu_data) / len(cpu_data) if cpu_data else 0,
                "max": max(v for _, v in cpu_data) if cpu_data else 0,
                "min": min(v for _, v in cpu_data) if cpu_data else 0,
                "data_points": len(cpu_data)
            },
            "memory": {
                "average": sum(v for _, v in memory_data) / len(memory_data) if memory_data else 0,
                "max": max(v for _, v in memory_data) if memory_data else 0,
                "min": min(v for _, v in memory_data) if memory_data else 0,
                "data_points": len(memory_data)
            },
            "disk": {
                "average": sum(v for _, v in disk_data) / len(disk_data) if disk_data else 0,
                "max": max(v for _, v in disk_data) if disk_data else 0,
                "min": min(v for _, v in disk_data) if disk_data else 0,
                "data_points": len(disk_data)
            }
        }
    
    def forecast_usage(self, hours_ahead: int = 24) -> Dict[str, float]:
        """Forecast resource usage"""
        # Simple linear forecast based on recent trend
        if len(self.cpu_history) < 10:
            return {}
        
        # Get recent values
        recent_cpu = [v for _, v in list(self.cpu_history)[-10:]]
        recent_memory = [v for _, v in list(self.memory_history)[-10:]]
        
        # Simple trend calculation
        cpu_trend = (recent_cpu[-1] - recent_cpu[0]) / len(recent_cpu)
        memory_trend = (recent_memory[-1] - recent_memory[0]) / len(recent_memory)
        
        # Forecast
        forecast = {
            "cpu": recent_cpu[-1] + (cpu_trend * hours_ahead),
            "memory": recent_memory[-1] + (memory_trend * hours_ahead)
        }
        
        return forecast









