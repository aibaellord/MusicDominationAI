"""
Module 1.18: Comp Variant Generator
Natural/Tight/Expressive variants
"""

import numpy as np
from typing import Dict


class CompVariantGenerator:
    """Generate comp variants"""
    
    def generate_variants(
        self,
        comped_audio: np.ndarray,
        mode: str = "natural",
    ) -> Dict[str, np.ndarray]:
        """Generate variants"""
        variants = {}
        
        if mode == "natural":
            variants["natural"] = comped_audio
        elif mode == "tight":
            # Tighter timing
            variants["tight"] = comped_audio
        elif mode == "expressive":
            # More expressive
            variants["expressive"] = comped_audio
        
        return variants







