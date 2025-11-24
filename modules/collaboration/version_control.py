"""
Version Control for Audio - Git-like Versioning
Git-like versioning system for audio projects.
"""

from __future__ import annotations

from typing import List, Dict, Any, Optional, Tuple
import json
import hashlib
import time
from datetime import datetime
from pathlib import Path


class AudioCommit:
    """Represents a version/commit in audio project"""
    
    def __init__(
        self,
        commit_id: str,
        parent_id: Optional[str],
        message: str,
        author: str,
        timestamp: float,
        audio_hash: str,
        processing_params: Dict[str, Any],
    ):
        self.commit_id = commit_id
        self.parent_id = parent_id
        self.message = message
        self.author = author
        self.timestamp = timestamp
        self.audio_hash = audio_hash
        self.processing_params = processing_params
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'commit_id': self.commit_id,
            'parent_id': self.parent_id,
            'message': self.message,
            'author': self.author,
            'timestamp': self.timestamp,
            'audio_hash': self.audio_hash,
            'processing_params': self.processing_params,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'AudioCommit':
        """Create from dictionary"""
        return cls(
            commit_id=data['commit_id'],
            parent_id=data.get('parent_id'),
            message=data['message'],
            author=data['author'],
            timestamp=data['timestamp'],
            audio_hash=data['audio_hash'],
            processing_params=data['processing_params'],
        )


class AudioRepository:
    """Git-like repository for audio projects"""
    
    def __init__(self, repo_path: str):
        self.repo_path = Path(repo_path)
        self.commits: Dict[str, AudioCommit] = {}
        self.head: Optional[str] = None
        self.branches: Dict[str, str] = {'main': None}  # branch_name -> commit_id
    
    def init(self):
        """Initialize repository"""
        self.repo_path.mkdir(parents=True, exist_ok=True)
        (self.repo_path / 'commits').mkdir(exist_ok=True)
        (self.repo_path / 'audio').mkdir(exit_ok=True)
    
    def commit(
        self,
        audio_hash: str,
        processing_params: Dict[str, Any],
        message: str,
        author: str,
        branch: str = 'main',
    ) -> str:
        """
        Create new commit.
        
        Args:
            audio_hash: Hash of audio file
            processing_params: Processing parameters
            message: Commit message
            author: Author name
            branch: Branch name
            
        Returns:
            Commit ID
        """
        # Generate commit ID
        commit_data = {
            'parent': self.branches.get(branch),
            'message': message,
            'author': author,
            'timestamp': time.time(),
            'audio_hash': audio_hash,
            'params': processing_params,
        }
        commit_str = json.dumps(commit_data, sort_keys=True)
        commit_id = hashlib.sha256(commit_str.encode()).hexdigest()[:16]
        
        # Create commit
        commit = AudioCommit(
            commit_id=commit_id,
            parent_id=self.branches.get(branch),
            message=message,
            author=author,
            timestamp=time.time(),
            audio_hash=audio_hash,
            processing_params=processing_params,
        )
        
        # Save commit
        self.commits[commit_id] = commit
        self._save_commit(commit)
        
        # Update branch
        self.branches[branch] = commit_id
        self.head = commit_id
        
        return commit_id
    
    def _save_commit(self, commit: AudioCommit):
        """Save commit to disk"""
        commit_file = self.repo_path / 'commits' / f"{commit.commit_id}.json"
        with open(commit_file, 'w') as f:
            json.dump(commit.to_dict(), f, indent=2)
    
    def get_commit(self, commit_id: str) -> Optional[AudioCommit]:
        """Get commit by ID"""
        if commit_id in self.commits:
            return self.commits[commit_id]
        
        # Try loading from disk
        commit_file = self.repo_path / 'commits' / f"{commit_id}.json"
        if commit_file.exists():
            with open(commit_file, 'r') as f:
                data = json.load(f)
                commit = AudioCommit.from_dict(data)
                self.commits[commit_id] = commit
                return commit
        
        return None
    
    def get_history(self, branch: str = 'main', max_commits: int = 50) -> List[AudioCommit]:
        """
        Get commit history.
        
        Args:
            branch: Branch name
            max_commits: Maximum number of commits
            
        Returns:
            List of commits (newest first)
        """
        history = []
        current_id = self.branches.get(branch)
        
        while current_id and len(history) < max_commits:
            commit = self.get_commit(current_id)
            if commit:
                history.append(commit)
                current_id = commit.parent_id
            else:
                break
        
        return history
    
    def create_branch(self, branch_name: str, from_commit: Optional[str] = None) -> str:
        """
        Create new branch.
        
        Args:
            branch_name: Branch name
            from_commit: Commit to branch from (default: current HEAD)
            
        Returns:
            Branch name
        """
        if from_commit is None:
            from_commit = self.head
        
        self.branches[branch_name] = from_commit
        return branch_name
    
    def checkout(self, commit_id: str) -> AudioCommit:
        """
        Checkout specific commit.
        
        Args:
            commit_id: Commit ID to checkout
            
        Returns:
            Commit object
        """
        commit = self.get_commit(commit_id)
        if commit:
            self.head = commit_id
        return commit
    
    def diff(self, commit1_id: str, commit2_id: str) -> Dict[str, Any]:
        """
        Compute diff between two commits.
        
        Args:
            commit1_id: First commit ID
            commit2_id: Second commit ID
            
        Returns:
            Diff dictionary
        """
        commit1 = self.get_commit(commit1_id)
        commit2 = self.get_commit(commit2_id)
        
        if not commit1 or not commit2:
            return {}
        
        diff = {
            'audio_changed': commit1.audio_hash != commit2.audio_hash,
            'params_diff': {},
        }
        
        # Compare parameters
        params1 = commit1.processing_params
        params2 = commit2.processing_params
        
        all_keys = set(params1.keys()) | set(params2.keys())
        for key in all_keys:
            val1 = params1.get(key)
            val2 = params2.get(key)
            if val1 != val2:
                diff['params_diff'][key] = {
                    'old': val1,
                    'new': val2,
                }
        
        return diff

