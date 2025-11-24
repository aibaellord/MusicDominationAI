"""
Advanced Configuration Management
Comprehensive configuration system for all maximum enhancements.
Profile management, presets, and dynamic configuration.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Any
import json
from pathlib import Path
from dataclasses import dataclass, asdict
import copy


@dataclass
class EnhancementPhaseConfig:
    """Configuration for a single enhancement phase."""
    enabled: bool = True
    weight: float = 1.0
    parameters: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.parameters is None:
            self.parameters = {}


@dataclass
class MaximumQualityConfig:
    """Complete configuration for maximum quality processing."""
    # Phase configurations
    phase1_mathematical: EnhancementPhaseConfig = None
    phase2_phase_coherence: EnhancementPhaseConfig = None
    phase3_golden_ratio: EnhancementPhaseConfig = None
    phase4_neural_ai: EnhancementPhaseConfig = None
    phase5_micro_dynamics: EnhancementPhaseConfig = None
    phase6_stem_innovations: EnhancementPhaseConfig = None
    phase7_optimization: EnhancementPhaseConfig = None
    
    # Global settings
    default_mode: str = "maximum"
    enable_gpu: bool = True
    enable_caching: bool = True
    cache_size: int = 1000
    
    # Quality targets
    target_phase_coherence: float = 0.95
    target_information_preservation: float = 0.99
    target_quality_score: float = 0.95
    
    def __post_init__(self):
        if self.phase1_mathematical is None:
            self.phase1_mathematical = EnhancementPhaseConfig()
        if self.phase2_phase_coherence is None:
            self.phase2_phase_coherence = EnhancementPhaseConfig()
        if self.phase3_golden_ratio is None:
            self.phase3_golden_ratio = EnhancementPhaseConfig()
        if self.phase4_neural_ai is None:
            self.phase4_neural_ai = EnhancementPhaseConfig()
        if self.phase5_micro_dynamics is None:
            self.phase5_micro_dynamics = EnhancementPhaseConfig()
        if self.phase6_stem_innovations is None:
            self.phase6_stem_innovations = EnhancementPhaseConfig()
        if self.phase7_optimization is None:
            self.phase7_optimization = EnhancementPhaseConfig()
    
    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'MaximumQualityConfig':
        """Create from dictionary."""
        config = cls()
        
        for key, value in data.items():
            if key.startswith("phase") and isinstance(value, dict):
                setattr(config, key, EnhancementPhaseConfig(**value))
            else:
                setattr(config, key, value)
        
        return config
    
    def save(self, filepath: str):
        """Save configuration to file."""
        with open(filepath, 'w') as f:
            json.dump(self.to_dict(), f, indent=2)
    
    @classmethod
    def load(cls, filepath: str) -> 'MaximumQualityConfig':
        """Load configuration from file."""
        with open(filepath, 'r') as f:
            data = json.load(f)
        return cls.from_dict(data)


class ConfigurationManager:
    """
    Manages configurations and presets.
    """
    
    def __init__(self, config_dir: Optional[str] = None):
        self.config_dir = Path(config_dir) if config_dir else Path.home() / ".auroramaximus" / "configs"
        self.config_dir.mkdir(parents=True, exist_ok=True)
        
        self.presets = {}
        self.load_presets()
    
    def create_preset(
        self,
        name: str,
        config: MaximumQualityConfig,
    ):
        """Create a new preset."""
        self.presets[name] = config
        self.save_preset(name, config)
    
    def get_preset(self, name: str) -> Optional[MaximumQualityConfig]:
        """Get preset by name."""
        return self.presets.get(name)
    
    def list_presets(self) -> List[str]:
        """List all available presets."""
        return list(self.presets.keys())
    
    def save_preset(self, name: str, config: MaximumQualityConfig):
        """Save preset to file."""
        preset_path = self.config_dir / f"{name}.json"
        config.save(str(preset_path))
    
    def load_preset(self, name: str) -> Optional[MaximumQualityConfig]:
        """Load preset from file."""
        preset_path = self.config_dir / f"{name}.json"
        if preset_path.exists():
            return MaximumQualityConfig.load(str(preset_path))
        return None
    
    def load_presets(self):
        """Load all presets from directory."""
        for preset_file in self.config_dir.glob("*.json"):
            name = preset_file.stem
            try:
                config = MaximumQualityConfig.load(str(preset_file))
                self.presets[name] = config
            except Exception as e:
                print(f"Error loading preset {name}: {e}")
    
    def get_default_config(self) -> MaximumQualityConfig:
        """Get default configuration."""
        return MaximumQualityConfig()
    
    def get_fast_config(self) -> MaximumQualityConfig:
        """Get fast processing configuration."""
        config = MaximumQualityConfig()
        config.default_mode = "fast"
        config.phase3_golden_ratio.enabled = False
        config.phase6_stem_innovations.enabled = False
        return config
    
    def get_maximum_config(self) -> MaximumQualityConfig:
        """Get maximum quality configuration."""
        config = MaximumQualityConfig()
        config.default_mode = "maximum"
        config.target_quality_score = 0.98
        return config








