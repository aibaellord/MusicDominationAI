"""
Automated Backup System
Automated backups for data and configurations.
"""

from __future__ import annotations

from typing import Dict, List, Optional
from datetime import datetime, timedelta
from pathlib import Path
import shutil
import json
import tarfile


class AutomatedBackup:
    """
    Automated backup system.
    """
    
    def __init__(self, backup_dir: str = "./backups"):
        self.backup_dir = Path(backup_dir)
        self.backup_dir.mkdir(parents=True, exist_ok=True)
        
        self.retention_days = 30
    
    def create_backup(
        self,
        source_paths: List[str],
        backup_name: Optional[str] = None,
    ) -> str:
        """
        Create backup of specified paths.
        
        Args:
            source_paths: List of paths to backup
            backup_name: Optional backup name
            
        Returns:
            Backup file path
        """
        if backup_name is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_name = f"backup_{timestamp}"
        
        backup_file = self.backup_dir / f"{backup_name}.tar.gz"
        
        # Create tar archive
        with tarfile.open(backup_file, 'w:gz') as tar:
            for source_path in source_paths:
                path = Path(source_path)
                if path.exists():
                    tar.add(path, arcname=path.name)
        
        # Create backup metadata
        metadata = {
            "backup_name": backup_name,
            "timestamp": datetime.now().isoformat(),
            "source_paths": source_paths,
            "backup_file": str(backup_file),
            "size_mb": backup_file.stat().st_size / (1024 * 1024),
        }
        
        metadata_file = self.backup_dir / f"{backup_name}_metadata.json"
        with open(metadata_file, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        return str(backup_file)
    
    def restore_backup(
        self,
        backup_file: str,
        restore_path: str,
    ) -> bool:
        """
        Restore from backup.
        
        Args:
            backup_file: Backup file path
            restore_path: Path to restore to
            
        Returns:
            True if successful
        """
        try:
            restore_dir = Path(restore_path)
            restore_dir.mkdir(parents=True, exist_ok=True)
            
            # Extract backup
            with tarfile.open(backup_file, 'r:gz') as tar:
                tar.extractall(restore_dir)
            
            return True
        except Exception as e:
            print(f"Restore failed: {e}")
            return False
    
    def cleanup_old_backups(self):
        """Clean up backups older than retention period."""
        cutoff_date = datetime.now() - timedelta(days=self.retention_days)
        
        for backup_file in self.backup_dir.glob("backup_*.tar.gz"):
            file_time = datetime.fromtimestamp(backup_file.stat().st_mtime)
            if file_time < cutoff_date:
                backup_file.unlink()
                # Also remove metadata
                metadata_file = backup_file.with_suffix('').with_suffix('_metadata.json')
                if metadata_file.exists():
                    metadata_file.unlink()

