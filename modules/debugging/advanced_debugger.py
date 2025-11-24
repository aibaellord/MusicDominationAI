"""
Advanced Debugging Tools
Comprehensive debugging for maximum quality processing.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import numpy as np
import json
from datetime import datetime
from pathlib import Path


class ProcessingDebugger:
    """
    Advanced debugging for processing pipeline.
    """
    
    def __init__(self, debug_dir: Optional[str] = None):
        self.debug_dir = Path(debug_dir) if debug_dir else Path("debug_output")
        self.debug_dir.mkdir(parents=True, exist_ok=True)
        
        self.debug_log = []
        self.checkpoints = {}
    
    def log_checkpoint(
        self,
        checkpoint_name: str,
        audio: np.ndarray,
        metadata: Optional[Dict] = None,
    ):
        """
        Save checkpoint for debugging.
        
        Args:
            checkpoint_name: Name of checkpoint
            audio: Audio at checkpoint
            metadata: Optional metadata
        """
        checkpoint = {
            "name": checkpoint_name,
            "timestamp": datetime.now().isoformat(),
            "audio_shape": audio.shape,
            "audio_stats": {
                "mean": float(np.mean(audio)),
                "std": float(np.std(audio)),
                "min": float(np.min(audio)),
                "max": float(np.max(audio)),
                "rms": float(np.sqrt(np.mean(audio ** 2))),
            },
            "metadata": metadata or {},
        }
        
        self.checkpoints[checkpoint_name] = checkpoint
        
        # Save audio
        try:
            import soundfile as sf
            audio_file = self.debug_dir / f"{checkpoint_name}.wav"
            sf.write(str(audio_file), audio, 44100)
            checkpoint["audio_file"] = str(audio_file)
        except Exception as e:
            checkpoint["audio_file_error"] = str(e)
        
        self.debug_log.append(checkpoint)
    
    def log_phase_result(
        self,
        phase_name: str,
        input_audio: np.ndarray,
        output_audio: np.ndarray,
        phase_report: Dict,
    ):
        """Log phase processing result."""
        # Calculate differences
        diff = output_audio - input_audio
        diff_stats = {
            "mean": float(np.mean(diff)),
            "std": float(np.std(diff)),
            "max_abs": float(np.max(np.abs(diff))),
            "rms": float(np.sqrt(np.mean(diff ** 2))),
        }
        
        phase_log = {
            "phase": phase_name,
            "timestamp": datetime.now().isoformat(),
            "input_stats": {
                "rms": float(np.sqrt(np.mean(input_audio ** 2))),
                "peak": float(np.max(np.abs(input_audio))),
            },
            "output_stats": {
                "rms": float(np.sqrt(np.mean(output_audio ** 2))),
                "peak": float(np.max(np.abs(output_audio))),
            },
            "difference_stats": diff_stats,
            "phase_report": phase_report,
        }
        
        self.debug_log.append(phase_log)
        
        # Save checkpoints
        self.log_checkpoint(f"phase_{phase_name}_input", input_audio, {"phase": phase_name})
        self.log_checkpoint(f"phase_{phase_name}_output", output_audio, {"phase": phase_name})
    
    def generate_debug_report(self, output_file: str):
        """Generate comprehensive debug report."""
        report = {
            "debug_session": {
                "start_time": self.debug_log[0]["timestamp"] if self.debug_log else None,
                "end_time": self.debug_log[-1]["timestamp"] if self.debug_log else None,
                "total_checkpoints": len(self.checkpoints),
                "total_phases_logged": len([l for l in self.debug_log if "phase" in l]),
            },
            "checkpoints": self.checkpoints,
            "debug_log": self.debug_log,
        }
        
        with open(output_file, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        print(f"Debug report saved to: {output_file}")
    
    def compare_checkpoints(
        self,
        checkpoint1: str,
        checkpoint2: str,
    ) -> Dict:
        """Compare two checkpoints."""
        if checkpoint1 not in self.checkpoints or checkpoint2 not in self.checkpoints:
            return {"error": "Checkpoint not found"}
        
        cp1 = self.checkpoints[checkpoint1]
        cp2 = self.checkpoints[checkpoint2]
        
        comparison = {
            "checkpoint1": checkpoint1,
            "checkpoint2": checkpoint2,
            "stats1": cp1["audio_stats"],
            "stats2": cp2["audio_stats"],
            "differences": {
                "rms_diff": cp2["audio_stats"]["rms"] - cp1["audio_stats"]["rms"],
                "peak_diff": cp2["audio_stats"]["max"] - cp1["audio_stats"]["max"],
            },
        }
        
        return comparison








