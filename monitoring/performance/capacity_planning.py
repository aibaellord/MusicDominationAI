"""
Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations



Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations





Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations



Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations






Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations



Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations





Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations



Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations






Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations



Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations





Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations



Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations






Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations



Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations





Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations



Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations


Capacity Planning
Capacity planning tools and forecasting.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)


class CapacityPlanning:
    """
    Capacity Planning Tools.
    
    Capabilities:
    - Capacity forecasting
    - Resource requirement planning
    - Growth projection
    - Scaling recommendations
    """
    
    def __init__(self):
        """Initialize Capacity Planning"""
        self.historical_data: List[Dict[str, Any]] = []
        
        logger.info("Capacity Planning initialized")
    
    def add_data_point(
        self,
        timestamp: datetime,
        cpu_usage: float,
        memory_usage: float,
        request_rate: float
    ):
        """Add historical data point"""
        self.historical_data.append({
            "timestamp": timestamp,
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "request_rate": request_rate
        })
    
    def forecast_capacity(
        self,
        days_ahead: int = 30,
        growth_rate: float = 0.1
    ) -> Dict[str, Any]:
        """Forecast capacity requirements"""
        if len(self.historical_data) < 7:
            return {"error": "Insufficient historical data"}
        
        # Get recent averages
        recent = self.historical_data[-7:]
        avg_cpu = sum(d["cpu_usage"] for d in recent) / len(recent)
        avg_memory = sum(d["memory_usage"] for d in recent) / len(recent)
        avg_requests = sum(d["request_rate"] for d in recent) / len(recent)
        
        # Project growth
        projected_cpu = avg_cpu * (1 + growth_rate) ** (days_ahead / 30)
        projected_memory = avg_memory * (1 + growth_rate) ** (days_ahead / 30)
        projected_requests = avg_requests * (1 + growth_rate) ** (days_ahead / 30)
        
        # Calculate required resources
        cpu_required = max(1, int(projected_cpu / 70))  # Assume 70% target utilization
        memory_required_gb = max(1, int((projected_memory / 100) * 16))  # Assume 16GB base
        
        return {
            "forecast_date": (datetime.now() + timedelta(days=days_ahead)).isoformat(),
            "projected_cpu_usage": projected_cpu,
            "projected_memory_usage": projected_memory,
            "projected_request_rate": projected_requests,
            "recommended_cpu_instances": cpu_required,
            "recommended_memory_gb": memory_required_gb,
            "growth_rate": growth_rate
        }
    
    def get_scaling_recommendations(
        self,
        current_usage: Dict[str, float],
        target_utilization: float = 70.0
    ) -> Dict[str, Any]:
        """Get scaling recommendations"""
        recommendations = {}
        
        # CPU scaling
        if current_usage.get("cpu_percent", 0) > target_utilization:
            scale_factor = current_usage["cpu_percent"] / target_utilization
            recommendations["cpu"] = {
                "action": "scale_up",
                "current_instances": 1,
                "recommended_instances": max(1, int(scale_factor)),
                "reason": f"CPU usage at {current_usage.get('cpu_percent', 0):.1f}% exceeds target"
            }
        
        # Memory scaling
        if current_usage.get("memory_percent", 0) > target_utilization:
            scale_factor = current_usage["memory_percent"] / target_utilization
            recommendations["memory"] = {
                "action": "scale_up",
                "current_gb": 16,
                "recommended_gb": max(16, int(16 * scale_factor)),
                "reason": f"Memory usage at {current_usage.get('memory_percent', 0):.1f}% exceeds target"
            }
        
        return recommendations









