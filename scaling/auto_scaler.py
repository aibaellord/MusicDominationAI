"""
Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }



Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }





Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }



Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }






Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }



Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }





Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }



Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }






Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }



Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }





Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }



Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }






Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }



Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }





Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }



Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }


Auto-Scaler
Intelligent auto-scaling engine.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime
from enum import Enum

logger = logging.getLogger(__name__)


class ScalingPolicy(Enum):
    """Scaling policies"""
    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"
    PREDICTIVE = "predictive"
    COST_OPTIMIZED = "cost_optimized"


class AutoScaler:
    """
    Intelligent Auto-Scaling Engine.
    
    Capabilities:
    - Horizontal auto-scaling based on metrics
    - Vertical scaling for resource-intensive operations
    - Predictive scaling based on historical patterns
    - Cost-optimized scaling strategies
    - Multi-region scaling support
    """
    
    def __init__(self):
        """Initialize Auto-Scaler"""
        self.scaling_policies: Dict[str, ScalingPolicy] = {}
        self.scaling_history: List[Dict[str, Any]] = []
        self.current_instances: Dict[str, int] = {}
        self.min_instances = 1
        self.max_instances = 100
        
        logger.info("Auto-Scaler initialized")
    
    def configure_scaling(
        self,
        service: str,
        policy: ScalingPolicy,
        min_instances: int = 1,
        max_instances: int = 10,
        target_cpu: float = 70.0,
        target_memory: float = 70.0
    ):
        """Configure scaling for a service"""
        self.scaling_policies[service] = {
            "policy": policy,
            "min_instances": min_instances,
            "max_instances": max_instances,
            "target_cpu": target_cpu,
            "target_memory": target_memory
        }
        self.current_instances[service] = min_instances
    
    def evaluate_scaling(
        self,
        service: str,
        metrics: Dict[str, float]
    ) -> Optional[Dict[str, Any]]:
        """Evaluate if scaling is needed"""
        if service not in self.scaling_policies:
            return None
        
        policy = self.scaling_policies[service]
        current = self.current_instances.get(service, policy["min_instances"])
        
        cpu_usage = metrics.get("cpu_percent", 0)
        memory_usage = metrics.get("memory_percent", 0)
        
        # Determine if scale up needed
        scale_up = False
        scale_down = False
        
        if cpu_usage > policy["target_cpu"] or memory_usage > policy["target_memory"]:
            if current < policy["max_instances"]:
                scale_up = True
        elif cpu_usage < policy["target_cpu"] * 0.5 and memory_usage < policy["target_memory"] * 0.5:
            if current > policy["min_instances"]:
                scale_down = True
        
        if scale_up:
            new_count = min(current + 1, policy["max_instances"])
            return {
                "action": "scale_up",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        elif scale_down:
            new_count = max(current - 1, policy["min_instances"])
            return {
                "action": "scale_down",
                "current_instances": current,
                "new_instances": new_count,
                "reason": f"Low usage: CPU: {cpu_usage:.1f}%, Memory: {memory_usage:.1f}%"
            }
        
        return None
    
    def execute_scaling(
        self,
        service: str,
        scaling_action: Dict[str, Any]
    ) -> bool:
        """Execute scaling action"""
        try:
            new_count = scaling_action["new_instances"]
            self.current_instances[service] = new_count
            
            self.scaling_history.append({
                "service": service,
                "action": scaling_action["action"],
                "from": scaling_action["current_instances"],
                "to": new_count,
                "timestamp": datetime.now(),
                "reason": scaling_action.get("reason")
            })
            
            logger.info(
                f"Scaled {service} {scaling_action['action']}: "
                f"{scaling_action['current_instances']} -> {new_count}"
            )
            
            return True
        except Exception as e:
            logger.error(f"Scaling failed for {service}: {e}")
            return False
    
    def get_scaling_status(self) -> Dict[str, Any]:
        """Get current scaling status"""
        return {
            "services": {
                service: {
                    "current_instances": self.current_instances.get(service, 0),
                    "policy": self.scaling_policies[service]["policy"].value if service in self.scaling_policies else None
                }
                for service in self.scaling_policies.keys()
            },
            "total_scaling_events": len(self.scaling_history),
            "recent_events": self.scaling_history[-5:] if self.scaling_history else []
        }









