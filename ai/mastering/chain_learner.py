"""
Automated Mastering Chains - Learn from Pros
Learn from professional masters and replicate successful chains.
"""

from __future__ import annotations

from typing import List, Dict, Any, Optional, Tuple
import numpy as np
import torch
import torch.nn as nn
from collections import defaultdict


class MasteringChainExtractor:
    """Extract mastering chain from professional audio"""
    
    def __init__(self):
        self.chains: List[Dict[str, Any]] = []
    
    def analyze_professional_master(
        self,
        audio: np.ndarray,
        sr: int,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Analyze professional master to extract chain characteristics.
        
        Args:
            audio: Professional master audio
            sr: Sample rate
            metadata: Optional metadata (genre, artist, etc.)
            
        Returns:
            Extracted chain characteristics
        """
        import librosa
        from dsp.metering import comprehensive_metering
        from dsp.psychoacoustics import lufs_integrated
        
        # Comprehensive analysis
        meters = comprehensive_metering(audio, sr)
        lufs = lufs_integrated(audio, sr)
        
        # Spectral analysis
        if audio.ndim > 1:
            mono = np.mean(audio, axis=1)
        else:
            mono = audio
        
        # Compute spectral characteristics
        fft = np.fft.rfft(mono)
        freqs = np.fft.rfftfreq(len(mono), 1.0 / sr)
        magnitude = np.abs(fft)
        
        # Frequency bands
        low_energy = np.sum(magnitude[freqs < 200] ** 2)
        mid_energy = np.sum(magnitude[(freqs >= 200) & (freqs < 5000)] ** 2)
        high_energy = np.sum(magnitude[freqs >= 5000] ** 2)
        total_energy = low_energy + mid_energy + high_energy
        
        # Extract chain characteristics
        chain = {
            'lufs': lufs,
            'peak_db': meters['peak']['db'],
            'dynamic_range': meters['dynamic_range']['dynamic_range_db'],
            'spectral_balance': {
                'low': float(low_energy / total_energy),
                'mid': float(mid_energy / total_energy),
                'high': float(high_energy / total_energy),
            },
            'harmonic_ratio': meters['harmonics']['harmonic_ratio'],
            'metadata': metadata or {},
        }
        
        self.chains.append(chain)
        return chain
    
    def find_similar_chains(
        self,
        target_features: Dict[str, Any],
        top_k: int = 5,
    ) -> List[Dict[str, Any]]:
        """
        Find similar mastering chains.
        
        Args:
            target_features: Target audio features
            top_k: Number of similar chains
            
        Returns:
            List of similar chains
        """
        if not self.chains:
            return []
        
        # Compute similarities
        similarities = []
        target_lufs = target_features.get('lufs', -14.0)
        target_spectral = target_features.get('spectral_balance', {})
        
        for chain in self.chains:
            # Similarity based on LUFS and spectral balance
            lufs_diff = abs(chain['lufs'] - target_lufs) / 20.0  # Normalize
            spectral_diff = 0.0
            if target_spectral:
                for band in ['low', 'mid', 'high']:
                    target_val = target_spectral.get(band, 0.33)
                    chain_val = chain['spectral_balance'].get(band, 0.33)
                    spectral_diff += abs(target_val - chain_val)
            
            similarity = 1.0 - (lufs_diff * 0.5 + spectral_diff * 0.5)
            similarities.append((chain, similarity))
        
        # Sort by similarity
        similarities.sort(key=lambda x: x[1], reverse=True)
        
        return [chain for chain, _ in similarities[:top_k]]


class ChainReplicator:
    """Replicate mastering chains"""
    
    def __init__(self):
        self.extractor = MasteringChainExtractor()
    
    def replicate_chain(
        self,
        target_audio: np.ndarray,
        sr: int,
        reference_chain: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        Replicate reference chain on target audio.
        
        Args:
            target_audio: Target audio to process
            sr: Sample rate
            reference_chain: Reference chain characteristics
            
        Returns:
            Processing parameters to replicate chain
        """
        from dsp.psychoacoustics import lufs_integrated
        from dsp.metering import spectral_balance
        
        # Analyze target
        target_lufs = lufs_integrated(target_audio, sr)
        target_spectral = spectral_balance(target_audio, sr)
        
        # Compute adjustments needed
        lufs_diff = reference_chain['lufs'] - target_lufs
        gain_db = lufs_diff
        
        # Spectral adjustments
        spectral_adjustments = {}
        for band in ['low', 'mid', 'high']:
            target_val = target_spectral.get(f'band_0_20-200hz', {}).get('energy', 0.0) if band == 'low' else \
                        target_spectral.get(f'band_1_200-2000hz', {}).get('energy', 0.0) if band == 'mid' else \
                        target_spectral.get(f'band_2_2000-8000hz', {}).get('energy', 0.0)
            ref_val = reference_chain['spectral_balance'].get(band, 0.33)
            
            # Convert to gain adjustment (simplified)
            if target_val > 0:
                ratio = ref_val / target_val
                spectral_adjustments[band] = 20.0 * np.log10(ratio + 1e-10)
            else:
                spectral_adjustments[band] = 0.0
        
        # Build processing chain
        chain_params = {
            'target_lufs': reference_chain['lufs'],
            'gain_adjustment_db': gain_db,
            'eq_adjustments': {
                'low': spectral_adjustments.get('low', 0.0),
                'mid': spectral_adjustments.get('mid', 0.0),
                'high': spectral_adjustments.get('high', 0.0),
            },
            'compression': {
                'ratio': 2.0 + abs(lufs_diff) * 0.1,  # More compression for louder targets
                'threshold': -12.0 - abs(lufs_diff) * 0.5,
            },
            'limiting': {
                'ceiling_db': -0.1,
                'lookahead_ms': 5.0,
            },
        }
        
        return chain_params
    
    def learn_from_professional(
        self,
        professional_audio: np.ndarray,
        sr: int,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Learn chain from professional master.
        
        Args:
            professional_audio: Professional master audio
            sr: Sample rate
            metadata: Optional metadata
            
        Returns:
            Learned chain characteristics
        """
        return self.extractor.analyze_professional_master(professional_audio, sr, metadata)


class AutomatedMastering:
    """Automated mastering using learned chains"""
    
    def __init__(self):
        self.replicator = ChainReplicator()
        self.learned_chains: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    
    def learn_chain(
        self,
        genre: str,
        professional_audio: np.ndarray,
        sr: int,
        metadata: Optional[Dict[str, Any]] = None,
    ):
        """Learn chain for specific genre"""
        chain = self.replicator.learn_from_professional(professional_audio, sr, metadata)
        self.learned_chains[genre].append(chain)
    
    def master_audio(
        self,
        audio: np.ndarray,
        sr: int,
        genre: Optional[str] = None,
        target_chain: Optional[Dict[str, Any]] = None,
    ) -> Tuple[np.ndarray, Dict[str, Any]]:
        """
        Master audio using learned chain.
        
        Args:
            audio: Input audio
            sr: Sample rate
            genre: Optional genre for chain selection
            target_chain: Optional target chain to replicate
            
        Returns:
            (mastered_audio, chain_params)
        """
        # Select chain
        if target_chain is None:
            if genre and genre in self.learned_chains:
                # Use average of learned chains for genre
                chains = self.learned_chains[genre]
                target_chain = {
                    'lufs': np.mean([c['lufs'] for c in chains]),
                    'spectral_balance': {
                        'low': np.mean([c['spectral_balance']['low'] for c in chains]),
                        'mid': np.mean([c['spectral_balance']['mid'] for c in chains]),
                        'high': np.mean([c['spectral_balance']['high'] for c in chains]),
                    },
                }
            else:
                # Default chain
                target_chain = {
                    'lufs': -14.0,
                    'spectral_balance': {'low': 0.3, 'mid': 0.4, 'high': 0.3},
                }
        
        # Replicate chain
        chain_params = self.replicator.replicate_chain(audio, sr, target_chain)
        
        # Apply processing (simplified - would use full DSP pipeline)
        from dsp.eq import apply_parametric_eq
        from dsp.compression import compress_multiband
        from dsp.limiter import limit_audio
        from dsp.psychoacoustics import lufs_integrated
        
        mastered = audio.copy()
        
        # EQ adjustments
        eq_bands = []
        if chain_params['eq_adjustments']['low'] != 0:
            eq_bands.append({'f0': 100.0, 'q': 1.0, 'gain_db': chain_params['eq_adjustments']['low']})
        if chain_params['eq_adjustments']['mid'] != 0:
            eq_bands.append({'f0': 2000.0, 'q': 1.0, 'gain_db': chain_params['eq_adjustments']['mid']})
        if chain_params['eq_adjustments']['high'] != 0:
            eq_bands.append({'f0': 10000.0, 'q': 1.0, 'gain_db': chain_params['eq_adjustments']['high']})
        
        if eq_bands:
            mastered = apply_parametric_eq(mastered, sr, eq_bands)
        
        # Compression
        comp_params = chain_params['compression']
        mastered = compress_multiband(
            mastered, sr,
            bands=[(20.0, 200.0), (200.0, 5000.0), (5000.0, 20000.0)],
            ratios=[comp_params['ratio']] * 3,
            thresholds=[comp_params['threshold']] * 3,
        )
        
        # Limiting
        limit_params = chain_params['limiting']
        mastered = limit_audio(mastered, sr, ceiling_db=limit_params['ceiling_db'], lookahead_ms=limit_params['lookahead_ms'])
        
        # Normalize to target LUFS
        current_lufs = lufs_integrated(mastered, sr)
        if current_lufs is not None:
            gain_db = chain_params['target_lufs'] - current_lufs
            gain_linear = 10.0 ** (gain_db / 20.0)
            mastered = mastered * gain_linear
        
        return mastered.astype(np.float32), chain_params

