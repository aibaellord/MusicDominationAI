"""
Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }



Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }





Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }



Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }






Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }



Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }





Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }



Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }






Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }



Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }





Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }



Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }






Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }



Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }





Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }



Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }


Bottleneck Detection
Automatic bottleneck detection and recommendations.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BottleneckDetector:
    """
    Automatic Bottleneck Detection System.
    
    Capabilities:
    - Automatic bottleneck identification
    - Performance bottleneck recommendations
    - Resource bottleneck detection
    - Dependency bottleneck detection
    """
    
    def __init__(self):
        """Initialize Bottleneck Detector"""
        self.detected_bottlenecks: List[Dict[str, Any]] = []
        self.thresholds = {
            "cpu": 80.0,
            "memory": 80.0,
            "disk_io": 80.0,
            "network": 80.0,
            "latency_p95": 1000.0,  # ms
            "error_rate": 5.0  # percent
        }
        
        logger.info("Bottleneck Detector initialized")
    
    def detect_bottlenecks(
        self,
        metrics: Dict[str, Any],
        performance_data: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Detect bottlenecks from metrics"""
        bottlenecks = []
        
        # CPU bottleneck
        if metrics.get("cpu", {}).get("percent", 0) > self.thresholds["cpu"]:
            bottlenecks.append({
                "type": "cpu",
                "severity": "high" if metrics["cpu"]["percent"] > 90 else "medium",
                "current": metrics["cpu"]["percent"],
                "threshold": self.thresholds["cpu"],
                "recommendation": "Scale horizontally or optimize CPU-intensive operations",
                "detected_at": datetime.now()
            })
        
        # Memory bottleneck
        if metrics.get("memory", {}).get("percent", 0) > self.thresholds["memory"]:
            bottlenecks.append({
                "type": "memory",
                "severity": "high" if metrics["memory"]["percent"] > 90 else "medium",
                "current": metrics["memory"]["percent"],
                "threshold": self.thresholds["memory"],
                "recommendation": "Increase memory allocation or optimize memory usage",
                "detected_at": datetime.now()
            })
        
        # Latency bottleneck
        if performance_data:
            p95_latency = performance_data.get("p95_latency_ms", 0)
            if p95_latency > self.thresholds["latency_p95"]:
                bottlenecks.append({
                    "type": "latency",
                    "severity": "high" if p95_latency > 2000 else "medium",
                    "current": p95_latency,
                    "threshold": self.thresholds["latency_p95"],
                    "recommendation": "Optimize slow queries, add caching, or scale",
                    "detected_at": datetime.now()
                })
        
        # Error rate bottleneck
        if performance_data:
            error_rate = performance_data.get("error_rate_percent", 0)
            if error_rate > self.thresholds["error_rate"]:
                bottlenecks.append({
                    "type": "error_rate",
                    "severity": "high" if error_rate > 10 else "medium",
                    "current": error_rate,
                    "threshold": self.thresholds["error_rate"],
                    "recommendation": "Investigate error sources and fix root causes",
                    "detected_at": datetime.now()
                })
        
        # Store detected bottlenecks
        self.detected_bottlenecks.extend(bottlenecks)
        
        return bottlenecks
    
    def get_recommendations(self) -> List[str]:
        """Get bottleneck recommendations"""
        recommendations = []
        
        for bottleneck in self.detected_bottlenecks[-10:]:  # Last 10
            recommendations.append(bottleneck["recommendation"])
        
        return list(set(recommendations))  # Remove duplicates
    
    def get_bottleneck_summary(self) -> Dict[str, Any]:
        """Get bottleneck summary"""
        by_type = {}
        for bottleneck in self.detected_bottlenecks:
            btype = bottleneck["type"]
            by_type[btype] = by_type.get(btype, 0) + 1
        
        return {
            "total_bottlenecks": len(self.detected_bottlenecks),
            "by_type": by_type,
            "recent": self.detected_bottlenecks[-5:] if self.detected_bottlenecks else []
        }









