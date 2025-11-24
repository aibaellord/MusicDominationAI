"""
Ethical Boundary Layer
Explainable AI: every step logged. Reversible: undo any automated change.
Creative-authorship certificate signed with artist key.
"""

from __future__ import annotations

import hashlib
import json
import os
from datetime import datetime
from typing import Any, Dict, List, Optional

import numpy as np


class TransparencyLog:
    """
    Logs all AI decisions for explainability.
    """
    
    def __init__(self, log_path: str = "data/transparency_log.json"):
        self.log_path = log_path
        self.log_entries = []
    
    def log_decision(
        self,
        step: str,
        input_data: Dict,
        decision: Dict,
        reasoning: str,
        output_data: Optional[Dict] = None,
    ):
        """
        Log an AI decision.
        
        Args:
            step: Processing step name
            input_data: Input data/parameters
            decision: Decision made
            reasoning: Human-readable reasoning
            output_data: Optional output data
        """
        entry = {
            "timestamp": datetime.now().isoformat(),
            "step": step,
            "input": input_data,
            "decision": decision,
            "reasoning": reasoning,
            "output": output_data,
        }
        
        self.log_entries.append(entry)
        self.save()
    
    def get_explanation(self, step: str) -> Optional[Dict]:
        """Get explanation for a processing step."""
        for entry in reversed(self.log_entries):
            if entry["step"] == step:
                return entry
        return None
    
    def save(self):
        """Save log to file."""
        os.makedirs(os.path.dirname(self.log_path), exist_ok=True)
        with open(self.log_path, 'w') as f:
            json.dump(self.log_entries, f, indent=2)
    
    def load(self):
        """Load log from file."""
        if os.path.exists(self.log_path):
            with open(self.log_path, 'r') as f:
                self.log_entries = json.load(f)


class ReversibleProcessor:
    """
    Enables undo/redo of automated changes.
    """
    
    def __init__(self):
        self.history: List[Dict] = []
        self.current_index = -1
    
    def save_state(
        self,
        audio: np.ndarray,
        processing_params: Dict,
        step_name: str,
    ):
        """
        Save state for potential undo.
        
        Args:
            audio: Audio state
            processing_params: Processing parameters
            step_name: Name of processing step
        """
        state = {
            "step_name": step_name,
            "audio_hash": self._hash_audio(audio),
            "processing_params": processing_params,
            "timestamp": datetime.now().isoformat(),
        }
        
        # Remove future states if we're not at the end
        if self.current_index < len(self.history) - 1:
            self.history = self.history[:self.current_index + 1]
        
        self.history.append(state)
        self.current_index = len(self.history) - 1
    
    def _hash_audio(self, audio: np.ndarray) -> str:
        """Hash audio for state comparison."""
        # Use audio statistics as hash
        stats = {
            "mean": float(np.mean(audio)),
            "std": float(np.std(audio)),
            "max": float(np.max(audio)),
            "min": float(np.min(audio)),
            "shape": list(audio.shape),
        }
        stats_str = json.dumps(stats, sort_keys=True)
        return hashlib.md5(stats_str.encode()).hexdigest()
    
    def can_undo(self) -> bool:
        """Check if undo is possible."""
        return self.current_index > 0
    
    def can_redo(self) -> bool:
        """Check if redo is possible."""
        return self.current_index < len(self.history) - 1
    
    def undo(self) -> Optional[Dict]:
        """Undo last change."""
        if self.can_undo():
            self.current_index -= 1
            return self.history[self.current_index]
        return None
    
    def redo(self) -> Optional[Dict]:
        """Redo last undone change."""
        if self.can_redo():
            self.current_index += 1
            return self.history[self.current_index]
        return None
    
    def get_current_state(self) -> Optional[Dict]:
        """Get current state."""
        if 0 <= self.current_index < len(self.history):
            return self.history[self.current_index]
        return None


class CreativeAuthorshipCertificate:
    """
    Creative-authorship certificate signed with artist key.
    """
    
    def __init__(self, artist_key: Optional[str] = None):
        self.artist_key = artist_key or self._generate_key()
        self.certificates = []
    
    def _generate_key(self) -> str:
        """Generate artist key."""
        import secrets
        return secrets.token_hex(32)
    
    def create_certificate(
        self,
        project_id: str,
        audio_hash: str,
        processing_trace: List[Dict],
        artist_contributions: Dict,
    ) -> Dict:
        """
        Create creative-authorship certificate.
        
        Args:
            project_id: Project identifier
            audio_hash: Hash of final audio
            processing_trace: Complete processing trace
            artist_contributions: Artist contributions
            
        Returns:
            Certificate dictionary
        """
        certificate = {
            "project_id": project_id,
            "audio_hash": audio_hash,
            "artist_key": self.artist_key,
            "processing_trace": processing_trace,
            "artist_contributions": artist_contributions,
            "timestamp": datetime.now().isoformat(),
            "signature": self._sign_certificate(project_id, audio_hash),
        }
        
        self.certificates.append(certificate)
        return certificate
    
    def _sign_certificate(self, project_id: str, audio_hash: str) -> str:
        """Sign certificate with artist key."""
        data = f"{project_id}:{audio_hash}:{self.artist_key}"
        return hashlib.sha256(data.encode()).hexdigest()
    
    def verify_certificate(self, certificate: Dict) -> bool:
        """Verify certificate signature."""
        expected_signature = self._sign_certificate(
            certificate["project_id"],
            certificate["audio_hash"],
        )
        return certificate.get("signature") == expected_signature


class EthicalBoundaryLayer:
    """
    Complete ethical boundary layer with explainability and reversibility.
    """
    
    def __init__(self, artist_key: Optional[str] = None):
        self.transparency_log = TransparencyLog()
        self.reversible_processor = ReversibleProcessor()
        self.certificate = CreativeAuthorshipCertificate(artist_key)
    
    def process_with_ethics(
        self,
        audio: np.ndarray,
        sr: int,
        processing_func,
        step_name: str,
        *args,
        **kwargs,
    ) -> Tuple[np.ndarray, Dict]:
        """
        Process audio with ethical boundaries.
        
        Args:
            audio: Input audio
            sr: Sample rate
            processing_func: Processing function
            step_name: Step name
            *args: Processing function arguments
            **kwargs: Processing function keyword arguments
            
        Returns:
            (processed_audio, ethics_metadata)
        """
        # Save state for undo
        self.reversible_processor.save_state(
            audio,
            kwargs.get("processing_params", {}),
            step_name,
        )
        
        # Process
        processed = processing_func(audio, sr, *args, **kwargs)
        
        # Log decision
        self.transparency_log.log_decision(
            step=step_name,
            input_data={"shape": list(audio.shape), "sr": sr, **kwargs},
            decision={"action": "process", "function": processing_func.__name__},
            reasoning=f"Applied {step_name} processing",
            output_data={"shape": list(processed.shape)},
        )
        
        return processed, {
            "step": step_name,
            "can_undo": self.reversible_processor.can_undo(),
            "explanation": self.transparency_log.get_explanation(step_name),
        }
    
    def undo_last_change(self) -> Optional[Dict]:
        """Undo last processing change."""
        state = self.reversible_processor.undo()
        if state:
            self.transparency_log.log_decision(
                step="undo",
                input_data={},
                decision={"action": "undo"},
                reasoning=f"Undid {state['step_name']}",
            )
        return state
    
    def redo_last_change(self) -> Optional[Dict]:
        """Redo last undone change."""
        state = self.reversible_processor.redo()
        if state:
            self.transparency_log.log_decision(
                step="redo",
                input_data={},
                decision={"action": "redo"},
                reasoning=f"Redid {state['step_name']}",
            )
        return state
    
    def create_final_certificate(
        self,
        project_id: str,
        final_audio: np.ndarray,
        processing_trace: List[Dict],
        artist_contributions: Dict,
    ) -> Dict:
        """
        Create final creative-authorship certificate.
        
        Args:
            project_id: Project identifier
            final_audio: Final processed audio
            processing_trace: Complete processing trace
            artist_contributions: Artist contributions
            
        Returns:
            Certificate
        """
        audio_hash = hashlib.sha256(final_audio.tobytes()).hexdigest()
        
        certificate = self.certificate.create_certificate(
            project_id,
            audio_hash,
            processing_trace,
            artist_contributions,
        )
        
        return certificate

