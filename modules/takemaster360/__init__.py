"""
TakeMaster360 - Advanced Recording & Comping System
30 comprehensive modules for professional take management and comping
"""

from modules.takemaster360.ingest import AdvancedIngestSystem
from modules.takemaster360.repair import (
    RNNoiseReducer,
    UNetDereverb,
    DeclipEngine,
)
from modules.takemaster360.features import (
    TransientMapper,
    YINPitchExtractor,
    ViterbiPitchSmoother,
)
from modules.takemaster360.segmentation import PhraseSegmenter
from modules.takemaster360.classifier import EnhancedTakeClassifier
from modules.takemaster360.fusion import ViterbiFusionEngine
from modules.takemaster360.stitching import SpectralStitcher
from modules.takemaster360.morphing import MorphingEngine
from modules.takemaster360.alignment import MicroTimingAligner
from modules.takemaster360.preservation import (
    FormantPreserver,
    VibratoPreserver,
)
from modules.takemaster360.emotion import EmotionalContourMapper
from modules.takemaster360.fades import AdaptiveFadeCurves
from modules.takemaster360.variants import CompVariantGenerator
from modules.takemaster360.blending import MultiTakeBlender
from modules.takemaster360.golden_ratio import GoldenRatioPlacer
from modules.takemaster360.silence import SilenceRepairer
from modules.takemaster360.metadata import MetadataTagger
from modules.takemaster360.audit import JSONAuditLogger
from modules.takemaster360.overrides import ManualOverrideHooks
from modules.takemaster360.preview import PreviewRenderer
from modules.takemaster360.export import DAWExporter, StemExporter
from modules.takemaster360.streaming import RealTimeStreamer
from modules.takemaster360.compatibility import CrossPlatformChecker
from modules.takemaster360.api import TakeMasterAPI

__all__ = [
    "AdvancedIngestSystem",
    "RNNoiseReducer",
    "UNetDereverb",
    "DeclipEngine",
    "TransientMapper",
    "YINPitchExtractor",
    "ViterbiPitchSmoother",
    "PhraseSegmenter",
    "EnhancedTakeClassifier",
    "ViterbiFusionEngine",
    "SpectralStitcher",
    "MorphingEngine",
    "MicroTimingAligner",
    "FormantPreserver",
    "VibratoPreserver",
    "EmotionalContourMapper",
    "AdaptiveFadeCurves",
    "CompVariantGenerator",
    "MultiTakeBlender",
    "GoldenRatioPlacer",
    "SilenceRepairer",
    "MetadataTagger",
    "JSONAuditLogger",
    "ManualOverrideHooks",
    "PreviewRenderer",
    "DAWExporter",
    "StemExporter",
    "RealTimeStreamer",
    "CrossPlatformChecker",
    "TakeMasterAPI",
]







