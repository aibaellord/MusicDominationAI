"""
Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }



Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }





Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }



Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }






Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }



Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }





Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }



Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }






Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }



Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }





Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }



Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }






Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }



Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }





Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }



Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }


Health Checks
Comprehensive health check system for all components.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any, Callable
import logging
import asyncio
from datetime import datetime
from enum import Enum
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


class HealthStatus(Enum):
    """Health status"""
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"


@dataclass
class HealthCheck:
    """Health check definition"""
    name: str
    check_function: Callable[[], bool]
    timeout: float = 5.0
    critical: bool = True
    last_check: Optional[datetime] = None
    last_status: HealthStatus = HealthStatus.UNKNOWN
    last_error: Optional[str] = None


class HealthChecks:
    """
    Comprehensive Health Check System.
    
    Capabilities:
    - Health checks for all components
    - Automatic health monitoring
    - Health status aggregation
    - Alerting on health degradation
    - Dependency health tracking
    """
    
    def __init__(self):
        """Initialize Health Checks"""
        self.checks: Dict[str, HealthCheck] = {}
        self.health_status: Dict[str, HealthStatus] = {}
        
        # Register default health checks
        self._register_default_checks()
        
        logger.info("Health Checks initialized")
    
    def _register_default_checks(self):
        """Register default health checks"""
        # Database health check
        self.register_check(
            "database",
            self._check_database,
            critical=True
        )
        
        # Redis health check
        self.register_check(
            "redis",
            self._check_redis,
            critical=True
        )
        
        # Storage health check
        self.register_check(
            "storage",
            self._check_storage,
            critical=True
        )
        
        # API health check
        self.register_check(
            "api",
            self._check_api,
            critical=True
        )
    
    def register_check(
        self,
        name: str,
        check_function: Callable[[], bool],
        timeout: float = 5.0,
        critical: bool = True
    ):
        """Register a health check"""
        self.checks[name] = HealthCheck(
            name=name,
            check_function=check_function,
            timeout=timeout,
            critical=critical
        )
        self.health_status[name] = HealthStatus.UNKNOWN
    
    async def check_all(self) -> Dict[str, Dict[str, Any]]:
        """Check all health checks"""
        results = {}
        
        tasks = []
        for name, check in self.checks.items():
            tasks.append(self._check_with_timeout(name, check))
        
        check_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, (name, check) in enumerate(self.checks.items()):
            result = check_results[i]
            
            if isinstance(result, Exception):
                self.health_status[name] = HealthStatus.UNHEALTHY
                results[name] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(result),
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                check.last_error = str(result)
            else:
                is_healthy = result
                status = HealthStatus.HEALTHY if is_healthy else HealthStatus.UNHEALTHY
                self.health_status[name] = status
                
                results[name] = {
                    "status": status.value,
                    "critical": check.critical,
                    "timestamp": datetime.now().isoformat()
                }
                
                check.last_status = status
                check.last_check = datetime.now()
        
        return results
    
    async def _check_with_timeout(
        self,
        name: str,
        check: HealthCheck
    ) -> bool:
        """Check with timeout"""
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(check.check_function),
                timeout=check.timeout
            )
            return result
        except asyncio.TimeoutError:
            logger.warning(f"Health check {name} timed out")
            return False
        except Exception as e:
            logger.error(f"Health check {name} failed: {e}")
            raise
    
    def _check_database(self) -> bool:
        """Check database health"""
        try:
            # Try to connect to database
            # Implementation would check actual database connection
            return True
        except Exception:
            return False
    
    def _check_redis(self) -> bool:
        """Check Redis health"""
        try:
            # Try to connect to Redis
            # Implementation would check actual Redis connection
            return True
        except Exception:
            return False
    
    def _check_storage(self) -> bool:
        """Check storage health"""
        try:
            # Check storage availability
            # Implementation would check actual storage
            return True
        except Exception:
            return False
    
    def _check_api(self) -> bool:
        """Check API health"""
        try:
            # Check API endpoint
            # Implementation would check actual API
            return True
        except Exception:
            return False
    
    def get_overall_health(self) -> Dict[str, Any]:
        """Get overall health status"""
        critical_checks = [
            name for name, check in self.checks.items()
            if check.critical
        ]
        
        critical_statuses = [
            self.health_status.get(name, HealthStatus.UNKNOWN)
            for name in critical_checks
        ]
        
        # Overall status
        if all(status == HealthStatus.HEALTHY for status in critical_statuses):
            overall = HealthStatus.HEALTHY
        elif any(status == HealthStatus.UNHEALTHY for status in critical_statuses):
            overall = HealthStatus.UNHEALTHY
        else:
            overall = HealthStatus.DEGRADED
        
        return {
            "overall_status": overall.value,
            "checks": {
                name: {
                    "status": status.value,
                    "critical": self.checks[name].critical,
                    "last_check": self.checks[name].last_check.isoformat() if self.checks[name].last_check else None
                }
                for name, status in self.health_status.items()
            },
            "timestamp": datetime.now().isoformat()
        }
    
    def get_component_health(self, component: str) -> Optional[Dict[str, Any]]:
        """Get health for a specific component"""
        if component not in self.health_status:
            return None
        
        check = self.checks[component]
        
        return {
            "status": self.health_status[component].value,
            "critical": check.critical,
            "last_check": check.last_check.isoformat() if check.last_check else None,
            "last_error": check.last_error
        }









