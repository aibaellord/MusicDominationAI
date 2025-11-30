"""
Distributed Processor
Distribute processing across network nodes.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from concurrent.futures import ThreadPoolExecutor
import logging

logger = logging.getLogger(__name__)


@dataclass
class ProcessingNode:
    """A processing node in the network."""
    node_id: str
    capacity: float  # 0-1 utilization
    specialization: str
    is_online: bool = True
    processed_count: int = 0


@dataclass
class DistributedResult:
    """Result of distributed processing."""
    audio: np.ndarray
    nodes_used: int
    total_processing_time: float
    quality_score: float


class DistributedProcessor:
    """
    Distribute processing across network nodes.
    
    - Load balancing
    - Parallel processing
    - Fault tolerance
    - Scalability
    """
    
    def __init__(self, sr: int = 44100, num_nodes: int = 16):
        """Initialize distributed processor."""
        self.sr = sr
        self.num_nodes = num_nodes
        
        # Create processing nodes
        self.nodes: List[ProcessingNode] = []
        specializations = ['enhance', 'clarity', 'warmth', 'dynamics']
        
        for i in range(num_nodes):
            node = ProcessingNode(
                node_id=f"node_{i:02d}",
                capacity=1.0,
                specialization=specializations[i % len(specializations)],
            )
            self.nodes.append(node)
        
        logger.info(f"DistributedProcessor initialized with {num_nodes} nodes")
    
    def process_distributed(
        self,
        audio: np.ndarray,
        strategy: str = 'parallel',
    ) -> DistributedResult:
        """
        Process audio across distributed nodes.
        
        Args:
            audio: Input audio
            strategy: 'parallel', 'segmented', 'specialized'
            
        Returns:
            DistributedResult
        """
        if strategy == 'parallel':
            return self._process_parallel(audio)
        elif strategy == 'segmented':
            return self._process_segmented(audio)
        elif strategy == 'specialized':
            return self._process_specialized(audio)
        else:
            return self._process_parallel(audio)
    
    def _process_parallel(self, audio: np.ndarray) -> DistributedResult:
        """Process in parallel on all nodes."""
        results = []
        
        with ThreadPoolExecutor(max_workers=self.num_nodes) as executor:
            futures = []
            for node in self.nodes:
                if node.is_online:
                    future = executor.submit(self._node_process, node, audio)
                    futures.append((node, future))
            
            for node, future in futures:
                try:
                    processed = future.result()
                    quality = self._calculate_quality(processed)
                    results.append({
                        'node': node,
                        'audio': processed,
                        'quality': quality,
                    })
                    node.processed_count += 1
                except Exception as e:
                    logger.warning(f"Node {node.node_id} failed: {e}")
        
        if not results:
            return DistributedResult(
                audio=audio,
                nodes_used=0,
                total_processing_time=0,
                quality_score=0,
            )
        
        # Select best result
        best = max(results, key=lambda r: r['quality'])
        
        return DistributedResult(
            audio=best['audio'],
            nodes_used=len(results),
            total_processing_time=0,  # Would measure in real implementation
            quality_score=best['quality'],
        )
    
    def _process_segmented(self, audio: np.ndarray) -> DistributedResult:
        """Segment audio and process on different nodes."""
        num_segments = len(self.nodes)
        segment_size = len(audio) // num_segments
        
        results = np.zeros_like(audio)
        nodes_used = 0
        
        with ThreadPoolExecutor(max_workers=self.num_nodes) as executor:
            futures = []
            
            for i, node in enumerate(self.nodes):
                if not node.is_online:
                    continue
                
                start = i * segment_size
                end = start + segment_size if i < num_segments - 1 else len(audio)
                segment = audio[start:end]
                
                future = executor.submit(self._node_process, node, segment)
                futures.append((i, start, end, future))
            
            for i, start, end, future in futures:
                try:
                    processed = future.result()
                    results[start:end] = processed
                    nodes_used += 1
                except Exception as e:
                    # Fall back to original
                    results[start:end] = audio[start:end]
                    logger.warning(f"Segment {i} failed: {e}")
        
        quality = self._calculate_quality(results)
        
        return DistributedResult(
            audio=results.astype(np.float32),
            nodes_used=nodes_used,
            total_processing_time=0,
            quality_score=quality,
        )
    
    def _process_specialized(self, audio: np.ndarray) -> DistributedResult:
        """Use specialized nodes for different processing."""
        current = audio.copy()
        nodes_used = 0
        
        # Process through each specialization
        for spec in ['enhance', 'clarity', 'warmth', 'dynamics']:
            spec_nodes = [n for n in self.nodes if n.specialization == spec and n.is_online]
            if spec_nodes:
                node = spec_nodes[0]
                current = self._node_process(node, current)
                nodes_used += 1
        
        quality = self._calculate_quality(current)
        
        return DistributedResult(
            audio=current.astype(np.float32),
            nodes_used=nodes_used,
            total_processing_time=0,
            quality_score=quality,
        )
    
    def _node_process(
        self,
        node: ProcessingNode,
        audio: np.ndarray,
    ) -> np.ndarray:
        """Process on a single node."""
        processed = audio.copy()
        
        if node.specialization == 'enhance':
            processed = self._apply_enhance(processed)
        elif node.specialization == 'clarity':
            processed = self._apply_clarity(processed)
        elif node.specialization == 'warmth':
            processed = self._apply_warmth(processed)
        elif node.specialization == 'dynamics':
            processed = self._apply_dynamics(processed)
        
        return processed.astype(np.float32)
    
    def _apply_enhance(self, audio: np.ndarray) -> np.ndarray:
        """Apply enhancement processing."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        boost = 1 + 0.2 * np.exp(-((freqs - 3000) / 1500) ** 2)
        fft = fft * boost
        
        return np.fft.irfft(fft, len(audio))
    
    def _apply_clarity(self, audio: np.ndarray) -> np.ndarray:
        """Apply clarity processing."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        boost = 1 + 0.15 * np.clip((freqs - 4000) / 4000, 0, 1)
        fft = fft * boost
        
        return np.fft.irfft(fft, len(audio))
    
    def _apply_warmth(self, audio: np.ndarray) -> np.ndarray:
        """Apply warmth processing."""
        return np.tanh(audio * 1.1) / np.tanh(1.1)
    
    def _apply_dynamics(self, audio: np.ndarray) -> np.ndarray:
        """Apply dynamics processing."""
        threshold = 0.4
        ratio = 1.2
        above = np.abs(audio) > threshold
        result = audio.copy()
        result[above] = np.sign(audio[above]) * (
            threshold + (np.abs(audio[above]) - threshold) * ratio
        )
        return np.clip(result, -1, 1)
    
    def _calculate_quality(self, audio: np.ndarray) -> float:
        """Calculate quality score."""
        if len(audio) == 0:
            return 0.0
        
        peak = np.max(np.abs(audio))
        rms = np.sqrt(np.mean(audio ** 2))
        
        peak_score = 1.0 if peak < 0.95 else max(0, 1 - (peak - 0.95) * 10)
        rms_score = min(1.0, rms / 0.1) if rms > 0.01 else 0.5
        
        return (peak_score + rms_score) / 2
    
    def get_node_stats(self) -> Dict[str, Any]:
        """Get node statistics."""
        return {
            'total_nodes': len(self.nodes),
            'online_nodes': sum(1 for n in self.nodes if n.is_online),
            'total_processed': sum(n.processed_count for n in self.nodes),
            'specializations': {
                spec: sum(1 for n in self.nodes if n.specialization == spec)
                for spec in ['enhance', 'clarity', 'warmth', 'dynamics']
            },
        }

