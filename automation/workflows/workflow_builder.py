"""
Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0



Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0





Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0



Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0






Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0



Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0





Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0



Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0






Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0



Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0





Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0



Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0






Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0



Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0





Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0



Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0


Workflow Builder
Visual workflow builder for creating workflows.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import logging
from .universal_orchestrator import WorkflowNode, NodeType, Workflow

logger = logging.getLogger(__name__)


class WorkflowBuilder:
    """
    Visual Workflow Builder.
    
    Provides drag-and-drop interface for building workflows.
    """
    
    def __init__(self):
        """Initialize Workflow Builder"""
        self.nodes: List[WorkflowNode] = []
        self.edges: List[Dict[str, str]] = []
        self.node_counter = 0
        
        logger.info("Workflow Builder initialized")
    
    def add_node(
        self,
        node_type: NodeType,
        name: str,
        operation: str,
        parameters: Optional[Dict[str, Any]] = None,
        position: Optional[Dict[str, float]] = None
    ) -> str:
        """Add a node to the workflow"""
        self.node_counter += 1
        node_id = f"node_{self.node_counter}"
        
        node = WorkflowNode(
            node_id=node_id,
            node_type=node_type,
            name=name,
            operation=operation,
            parameters=parameters or {},
            position=position or {"x": 0, "y": 0}
        )
        
        self.nodes.append(node)
        
        return node_id
    
    def connect_nodes(self, from_node_id: str, to_node_id: str):
        """Connect two nodes"""
        self.edges.append({
            "from": from_node_id,
            "to": to_node_id
        })
    
    def build(self, name: str, description: str, category: str = "custom") -> Workflow:
        """Build the workflow"""
        from .universal_orchestrator import Workflow
        from datetime import datetime
        
        workflow = Workflow(
            workflow_id=f"workflow_{datetime.now().timestamp()}",
            name=name,
            description=description,
            nodes=self.nodes.copy(),
            edges=self.edges.copy(),
            category=category
        )
        
        return workflow
    
    def reset(self):
        """Reset the builder"""
        self.nodes = []
        self.edges = []
        self.node_counter = 0









