"""
Modules 1.26-1.27: Export Systems
DAW session and stem export
"""

import numpy as np
import soundfile as sf
from typing import Dict, List
from pathlib import Path


class DAWExporter:
    """Export to DAW session formats"""
    
    def export(
        self,
        audio: np.ndarray,
        sr: int,
        output_path: str,
        format: str = "wav",
    ) -> str:
        """Export audio"""
        sf.write(output_path, audio, sr)
        return output_path


class StemExporter:
    """Export individual stems"""
    
    def export_stems(
        self,
        stems: Dict[str, np.ndarray],
        sr: int,
        output_dir: str,
    ) -> List[str]:
        """Export stems"""
        output_paths = []
        for name, audio in stems.items():
            path = Path(output_dir) / f"{name}.wav"
            sf.write(str(path), audio, sr)
            output_paths.append(str(path))
        return output_paths







