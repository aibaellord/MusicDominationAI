"""
DVC-style Dataset Lineage Tracking
Tracks dataset versions, dependencies, and provenance.
"""

from __future__ import annotations

import os
import json
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional, List

try:
    import dvc.api
    DVC_AVAILABLE = True
except ImportError:
    DVC_AVAILABLE = False

from ai.utils import get_cache_dir


class DatasetLineage:
    """
    Track dataset versions and dependencies (DVC-style if available, else file-based).
    """
    
    def __init__(self, lineage_dir: Optional[str] = None):
        """
        Args:
            lineage_dir: Directory for lineage metadata
        """
        self.lineage_dir = Path(lineage_dir or os.path.join(get_cache_dir(), "lineage"))
        self.lineage_dir.mkdir(parents=True, exist_ok=True)
        self.lineage_file = self.lineage_dir / "lineage.json"
        self._load_lineage()
    
    def _load_lineage(self):
        """Load lineage data"""
        if self.lineage_file.exists():
            with open(self.lineage_file, "r") as f:
                self._lineage = json.load(f)
        else:
            self._lineage = {}
    
    def _save_lineage(self):
        """Save lineage data"""
        with open(self.lineage_file, "w") as f:
            json.dump(self._lineage, f, indent=2)
    
    def _compute_hash(self, path: str) -> str:
        """Compute content hash of file or directory"""
        path_obj = Path(path)
        if path_obj.is_file():
            with open(path_obj, "rb") as f:
                return hashlib.sha256(f.read()).hexdigest()
        elif path_obj.is_dir():
            hasher = hashlib.sha256()
            for file_path in sorted(path_obj.rglob("*")):
                if file_path.is_file():
                    with open(file_path, "rb") as f:
                        hasher.update(f.read())
            return hasher.hexdigest()
        else:
            return ""
    
    def register_dataset(
        self,
        name: str,
        path: str,
        version: Optional[str] = None,
        dependencies: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> str:
        """
        Register a dataset version.
        
        Args:
            name: Dataset name
            path: Path to dataset (file or directory)
            version: Optional version string (auto-generated if None)
            dependencies: List of dependency dataset names
            metadata: Additional metadata
            
        Returns:
            Version string
        """
        if version is None:
            version = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        content_hash = self._compute_hash(path)
        
        if name not in self._lineage:
            self._lineage[name] = {}
        
        self._lineage[name][version] = {
            "path": str(path),
            "content_hash": content_hash,
            "version": version,
            "dependencies": dependencies or [],
            "metadata": metadata or {},
            "registered_at": datetime.now().isoformat(),
        }
        
        self._save_lineage()
        return version
    
    def get_dataset(self, name: str, version: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """Get dataset metadata"""
        if version is None:
            version = self.latest_version(name)
            if version is None:
                return None
        
        return self._lineage.get(name, {}).get(version)
    
    def latest_version(self, name: str) -> Optional[str]:
        """Get latest version of a dataset"""
        versions = list(self._lineage.get(name, {}).keys())
        return sorted(versions)[-1] if versions else None
    
    def list_datasets(self) -> List[str]:
        """List all registered datasets"""
        return list(self._lineage.keys())
    
    def get_dependencies(self, name: str, version: Optional[str] = None) -> List[str]:
        """Get dependency chain for a dataset"""
        dataset = self.get_dataset(name, version)
        if dataset is None:
            return []
        
        deps = []
        for dep_name in dataset.get("dependencies", []):
            deps.append(dep_name)
            deps.extend(self.get_dependencies(dep_name))
        return list(set(deps))


# Global lineage instance
_lineage_instance: Optional[DatasetLineage] = None


def get_lineage() -> DatasetLineage:
    """Get global lineage instance"""
    global _lineage_instance
    if _lineage_instance is None:
        _lineage_instance = DatasetLineage()
    return _lineage_instance

