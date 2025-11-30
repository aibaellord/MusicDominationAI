"""
Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]



Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]





Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]



Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]






Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]



Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]





Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]



Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]






Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]



Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]





Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]



Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]






Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]



Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]





Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]



Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]


Application Performance Monitoring
APM integration (New Relic, Datadog, or custom).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
import time
from datetime import datetime
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class APM:
    """
    Application Performance Monitoring.
    
    Capabilities:
    - APM integration (New Relic, Datadog, or custom)
    - Automatic performance regression detection
    - Transaction tracing
    - Error tracking
    - Performance profiling
    """
    
    def __init__(self, provider: str = "custom"):
        """Initialize APM"""
        self.provider = provider
        self.transactions: List[Dict[str, Any]] = []
        self.performance_baselines: Dict[str, float] = {}
        self.regressions: List[Dict[str, Any]] = []
        
        logger.info(f"APM initialized with provider: {provider}")
    
    @contextmanager
    def trace_transaction(
        self,
        transaction_name: str,
        transaction_type: str = "custom"
    ):
        """Trace a transaction"""
        start_time = time.time()
        start_cpu = time.process_time()
        
        transaction = {
            "name": transaction_name,
            "type": transaction_type,
            "start_time": datetime.now(),
            "status": "running"
        }
        
        try:
            yield transaction
            
            transaction["status"] = "completed"
            transaction["success"] = True
            
        except Exception as e:
            transaction["status"] = "failed"
            transaction["success"] = False
            transaction["error"] = str(e)
            raise
        
        finally:
            end_time = time.time()
            end_cpu = time.process_time()
            
            transaction["duration"] = end_time - start_time
            transaction["cpu_time"] = end_cpu - start_cpu
            transaction["end_time"] = datetime.now()
            
            self.transactions.append(transaction)
            
            # Check for performance regression
            self._check_regression(transaction_name, transaction["duration"])
    
    def _check_regression(self, transaction_name: str, duration: float):
        """Check for performance regression"""
        baseline = self.performance_baselines.get(transaction_name)
        
        if baseline:
            # Check if duration exceeds baseline by 20%
            if duration > baseline * 1.2:
                self.regressions.append({
                    "transaction": transaction_name,
                    "baseline": baseline,
                    "actual": duration,
                    "increase_percent": ((duration - baseline) / baseline) * 100,
                    "timestamp": datetime.now()
                })
                logger.warning(
                    f"Performance regression detected for {transaction_name}: "
                    f"{duration:.2f}s (baseline: {baseline:.2f}s)"
                )
        else:
            # Set initial baseline
            self.performance_baselines[transaction_name] = duration
    
    def get_performance_summary(self) -> Dict[str, Any]:
        """Get performance summary"""
        if not self.transactions:
            return {"total_transactions": 0}
        
        recent_transactions = [
            t for t in self.transactions
            if (datetime.now() - t["start_time"]).total_seconds() < 3600
        ]
        
        if recent_transactions:
            avg_duration = sum(t["duration"] for t in recent_transactions) / len(recent_transactions)
            p95_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.95)]
            p99_duration = sorted([t["duration"] for t in recent_transactions])[int(len(recent_transactions) * 0.99)]
        else:
            avg_duration = p95_duration = p99_duration = 0.0
        
        return {
            "total_transactions": len(self.transactions),
            "recent_transactions": len(recent_transactions),
            "average_duration": avg_duration,
            "p95_duration": p95_duration,
            "p99_duration": p99_duration,
            "performance_regressions": len(self.regressions),
            "baselines": len(self.performance_baselines)
        }
    
    def get_regressions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent performance regressions"""
        return sorted(
            self.regressions,
            key=lambda x: x["timestamp"],
            reverse=True
        )[:limit]









