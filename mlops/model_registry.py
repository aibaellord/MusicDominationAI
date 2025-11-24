"""
MLflow-style Model Registry
Manages model versions, metrics, lineage, and deployment.
"""

from __future__ import annotations

import os
import json
import shutil
from datetime import datetime
from typing import Dict, Any, Optional, List
from pathlib import Path

try:
    import mlflow
    import mlflow.pytorch
    MLFLOW_AVAILABLE = True
except ImportError:
    MLFLOW_AVAILABLE = False

from ai.utils import get_cache_dir


class ModelRegistry:
    """
    Model registry with MLflow integration (if available) or file-based fallback.
    """
    
    def __init__(self, tracking_uri: Optional[str] = None, registry_dir: Optional[str] = None):
        """
        Args:
            tracking_uri: MLflow tracking URI (default: file://./mlruns)
            registry_dir: Directory for file-based registry (if MLflow unavailable)
        """
        self.use_mlflow = MLFLOW_AVAILABLE
        if self.use_mlflow:
            if tracking_uri:
                mlflow.set_tracking_uri(tracking_uri)
            else:
                mlflow.set_tracking_uri(f"file://{os.path.join(get_cache_dir(), 'mlruns')}")
        else:
            self.registry_dir = Path(registry_dir or os.path.join(get_cache_dir(), "model_registry"))
            self.registry_dir.mkdir(parents=True, exist_ok=True)
            self.registry_file = self.registry_dir / "registry.json"
            self._load_registry()
    
    def _load_registry(self):
        """Load file-based registry"""
        if self.registry_file.exists():
            with open(self.registry_file, "r") as f:
                self._registry = json.load(f)
        else:
            self._registry = {}
    
    def _save_registry(self):
        """Save file-based registry"""
        with open(self.registry_file, "w") as f:
            json.dump(self._registry, f, indent=2)
    
    def register_model(
        self,
        name: str,
        model_path: str,
        version: Optional[str] = None,
        metrics: Optional[Dict[str, float]] = None,
        params: Optional[Dict[str, Any]] = None,
        tags: Optional[Dict[str, str]] = None,
        description: Optional[str] = None,
    ) -> str:
        """
        Register a model version.
        
        Returns:
            Version string (auto-generated if not provided)
        """
        if version is None:
            version = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if self.use_mlflow:
            with mlflow.start_run():
                mlflow.log_params(params or {})
                mlflow.log_metrics(metrics or {})
                if tags:
                    for k, v in tags.items():
                        mlflow.set_tag(k, v)
                mlflow.pytorch.log_model(
                    pytorch_model=model_path,
                    artifact_path="model",
                    registered_model_name=name,
                )
                return version
        else:
            # File-based registry
            if name not in self._registry:
                self._registry[name] = {}
            
            model_dir = self.registry_dir / name / version
            model_dir.mkdir(parents=True, exist_ok=True)
            
            # Copy model to registry
            if os.path.isdir(model_path):
                shutil.copytree(model_path, model_dir / "model", dirs_exist_ok=True)
            else:
                shutil.copy2(model_path, model_dir / "model")
            
            # Save metadata
            metadata = {
                "version": version,
                "path": str(model_dir / "model"),
                "metrics": metrics or {},
                "params": params or {},
                "tags": tags or {},
                "description": description,
                "registered_at": datetime.now().isoformat(),
            }
            with open(model_dir / "metadata.json", "w") as f:
                json.dump(metadata, f, indent=2)
            
            self._registry[name][version] = metadata
            self._save_registry()
            return version
    
    def get_model(self, name: str, version: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """Get model metadata and path"""
        if version is None:
            version = self.latest_version(name)
            if version is None:
                return None
        
        if self.use_mlflow:
            try:
                model_uri = f"models:/{name}/{version}"
                return {
                    "name": name,
                    "version": version,
                    "path": mlflow.pytorch.load_model(model_uri),
                    "uri": model_uri,
                }
            except Exception:
                return None
        else:
            return self._registry.get(name, {}).get(version)
    
    def latest_version(self, name: str) -> Optional[str]:
        """Get latest version of a model"""
        if self.use_mlflow:
            try:
                from mlflow.tracking import MlflowClient
                client = MlflowClient()
                versions = [mv.version for mv in client.get_latest_versions(name)]
                return sorted(versions)[-1] if versions else None
            except Exception:
                return None
        else:
            versions = list(self._registry.get(name, {}).keys())
            return sorted(versions)[-1] if versions else None
    
    def list_models(self) -> List[str]:
        """List all registered model names"""
        if self.use_mlflow:
            try:
                from mlflow.tracking import MlflowClient
                client = MlflowClient()
                return [m.name for m in client.search_registered_models()]
            except Exception:
                return []
        else:
            return list(self._registry.keys())
    
    def list_versions(self, name: str) -> List[str]:
        """List all versions of a model"""
        if self.use_mlflow:
            try:
                from mlflow.tracking import MlflowClient
                client = MlflowClient()
                return [mv.version for mv in client.search_model_versions(f"name='{name}'")]
            except Exception:
                return []
        else:
            return sorted(self._registry.get(name, {}).keys())


# Global registry instance
_registry_instance: Optional[ModelRegistry] = None


def get_registry() -> ModelRegistry:
    """Get global registry instance"""
    global _registry_instance
    if _registry_instance is None:
        _registry_instance = ModelRegistry()
    return _registry_instance


def register_model(name: str, version: str, path: str, metrics: Optional[Dict[str, Any]] = None) -> None:
    """Legacy function for backward compatibility"""
    get_registry().register_model(name, path, version=version, metrics=metrics)


def get_model(name: str, version: str) -> Optional[Dict[str, Any]]:
    """Legacy function for backward compatibility"""
    return get_registry().get_model(name, version)


def latest_version(name: str) -> Optional[str]:
    """Legacy function for backward compatibility"""
    return get_registry().latest_version(name)
