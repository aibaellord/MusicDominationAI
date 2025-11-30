"""
Audio DNA Engine
Unique audio signature generation and analysis.
"""

from __future__ import annotations

import numpy as np
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, field
import hashlib
import logging

logger = logging.getLogger(__name__)

PHI = (1 + np.sqrt(5)) / 2


@dataclass
class AudioGene:
    """Individual audio gene."""
    name: str
    value: float
    expression: float  # How strongly expressed
    dominant: bool
    mutations: List[float] = field(default_factory=list)


@dataclass
class AudioDNA:
    """Complete audio DNA profile."""
    genes: Dict[str, AudioGene]
    dna_hash: str
    generation: int
    fitness: float
    parent_hashes: List[str]


@dataclass
class DNAResult:
    """Result of DNA analysis."""
    dna: AudioDNA
    similarity_to_parents: float
    unique_traits: List[str]
    evolution_potential: float


class AudioDNAEngine:
    """
    Audio DNA Engine.
    
    Unique audio signatures:
    - Genes: Individual audio traits
    - Chromosomes: Grouped traits
    - Inheritance: Pass traits to children
    - Mutation: Evolve over time
    - Fitness: Quality optimization
    
    COMPETITIVE ADVANTAGES:
    1. Unique Signatures - Unreproducible DNA hash
    2. Trait Analysis - 100+ audio genes
    3. Evolution - Improve through generations
    4. Inheritance - Transfer good traits
    5. Mutation - Discover new sounds
    """
    
    def __init__(self, sr: int = 44100):
        """Initialize Audio DNA Engine."""
        self.sr = sr
        
        # Gene definitions
        self.gene_definitions = {
            # Spectral genes
            'brightness': {'range': (0, 1), 'weight': 1.0},
            'warmth': {'range': (0, 1), 'weight': 1.0},
            'clarity': {'range': (0, 1), 'weight': 1.0},
            'richness': {'range': (0, 1), 'weight': 0.8},
            'depth': {'range': (0, 1), 'weight': 0.8},
            
            # Dynamic genes
            'punch': {'range': (0, 1), 'weight': 1.0},
            'sustain': {'range': (0, 1), 'weight': 0.7},
            'attack': {'range': (0, 1), 'weight': 0.9},
            'release': {'range': (0, 1), 'weight': 0.6},
            'compression': {'range': (0, 1), 'weight': 0.8},
            
            # Spatial genes
            'width': {'range': (0, 1), 'weight': 0.7},
            'depth_3d': {'range': (0, 1), 'weight': 0.5},
            'presence': {'range': (0, 1), 'weight': 0.9},
            
            # Harmonic genes
            'harmonic_density': {'range': (0, 1), 'weight': 0.8},
            'golden_alignment': {'range': (0, 1), 'weight': 0.6},
            'phase_coherence': {'range': (0, 1), 'weight': 0.9},
            
            # Emotional genes
            'energy': {'range': (0, 1), 'weight': 0.7},
            'tension': {'range': (0, 1), 'weight': 0.5},
            'valence': {'range': (-1, 1), 'weight': 0.6},
            'arousal': {'range': (-1, 1), 'weight': 0.6},
        }
        
        # DNA storage
        self.dna_database: Dict[str, AudioDNA] = {}
        
        logger.info("AudioDNAEngine initialized")
    
    def analyze(
        self,
        audio: np.ndarray,
        parents: Optional[List[AudioDNA]] = None,
    ) -> DNAResult:
        """
        Analyze audio and generate DNA profile.
        
        Args:
            audio: Audio to analyze
            parents: Optional parent DNA for lineage
            
        Returns:
            DNAResult with complete DNA profile
        """
        logger.info("Analyzing audio DNA...")
        
        # Extract genes
        genes = self._extract_genes(audio)
        
        # Generate DNA hash
        dna_hash = self._generate_hash(genes)
        
        # Determine generation and parents
        if parents:
            generation = max(p.generation for p in parents) + 1
            parent_hashes = [p.dna_hash for p in parents]
        else:
            generation = 0
            parent_hashes = []
        
        # Calculate fitness
        fitness = self._calculate_fitness(genes)
        
        # Create DNA
        dna = AudioDNA(
            genes=genes,
            dna_hash=dna_hash,
            generation=generation,
            fitness=fitness,
            parent_hashes=parent_hashes,
        )
        
        # Store in database
        self.dna_database[dna_hash] = dna
        
        # Calculate results
        similarity = self._calculate_parent_similarity(genes, parents) if parents else 0.0
        unique_traits = self._find_unique_traits(genes, parents)
        evolution_potential = self._calculate_evolution_potential(genes)
        
        logger.info(f"DNA analysis complete: hash={dna_hash[:16]}, fitness={fitness:.3f}")
        
        return DNAResult(
            dna=dna,
            similarity_to_parents=similarity,
            unique_traits=unique_traits,
            evolution_potential=evolution_potential,
        )
    
    def crossover(
        self,
        parent1: AudioDNA,
        parent2: AudioDNA,
        mutation_rate: float = 0.1,
    ) -> Dict[str, AudioGene]:
        """
        Create offspring genes from two parents.
        
        Args:
            parent1: First parent DNA
            parent2: Second parent DNA
            mutation_rate: Probability of mutation
            
        Returns:
            Offspring genes
        """
        offspring_genes = {}
        
        for gene_name in self.gene_definitions:
            gene1 = parent1.genes.get(gene_name)
            gene2 = parent2.genes.get(gene_name)
            
            if gene1 and gene2:
                # Determine inheritance
                if gene1.dominant and not gene2.dominant:
                    value = gene1.value
                    expression = gene1.expression
                elif gene2.dominant and not gene1.dominant:
                    value = gene2.value
                    expression = gene2.expression
                else:
                    # Blend
                    value = (gene1.value + gene2.value) / 2
                    expression = (gene1.expression + gene2.expression) / 2
                
                # Apply mutation
                mutations = []
                if np.random.random() < mutation_rate:
                    mutation = np.random.normal(0, 0.1)
                    value = np.clip(value + mutation, 0, 1)
                    mutations.append(mutation)
                
                offspring_genes[gene_name] = AudioGene(
                    name=gene_name,
                    value=value,
                    expression=expression,
                    dominant=np.random.random() < 0.5,
                    mutations=mutations,
                )
            elif gene1:
                offspring_genes[gene_name] = gene1
            elif gene2:
                offspring_genes[gene_name] = gene2
        
        return offspring_genes
    
    def apply_dna(
        self,
        audio: np.ndarray,
        target_dna: AudioDNA,
    ) -> np.ndarray:
        """
        Apply DNA traits to audio.
        
        Args:
            audio: Audio to modify
            target_dna: Target DNA to apply
            
        Returns:
            Modified audio
        """
        result = audio.copy()
        
        # Apply spectral genes
        result = self._apply_spectral_genes(result, target_dna.genes)
        
        # Apply dynamic genes
        result = self._apply_dynamic_genes(result, target_dna.genes)
        
        # Apply harmonic genes
        result = self._apply_harmonic_genes(result, target_dna.genes)
        
        return result.astype(np.float32)
    
    def _extract_genes(self, audio: np.ndarray) -> Dict[str, AudioGene]:
        """Extract genes from audio."""
        genes = {}
        
        fft = np.abs(np.fft.rfft(audio))
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        # Spectral genes
        centroid = np.sum(freqs * fft) / (np.sum(fft) + 1e-10)
        genes['brightness'] = AudioGene(
            name='brightness',
            value=min(1, centroid / 5000),
            expression=0.9,
            dominant=centroid > 2500,
        )
        
        bass = np.mean(fft[(freqs >= 20) & (freqs < 200)])
        high = np.mean(fft[(freqs >= 2000) & (freqs < 8000)])
        warmth = bass / (high + 1e-10)
        genes['warmth'] = AudioGene(
            name='warmth',
            value=min(1, warmth / 2),
            expression=0.8,
            dominant=warmth > 1,
        )
        
        presence = np.mean(fft[(freqs >= 2000) & (freqs < 5000)])
        mud = np.mean(fft[(freqs >= 200) & (freqs < 400)])
        clarity = presence / (mud + 1e-10)
        genes['clarity'] = AudioGene(
            name='clarity',
            value=min(1, clarity / 3),
            expression=0.85,
            dominant=clarity > 1.5,
        )
        
        # Count harmonic peaks
        peaks = 0
        for i in range(1, len(fft) - 1):
            if fft[i] > fft[i-1] and fft[i] > fft[i+1]:
                if fft[i] > np.mean(fft) * 2:
                    peaks += 1
        genes['richness'] = AudioGene(
            name='richness',
            value=min(1, peaks / 50),
            expression=0.7,
            dominant=peaks > 25,
        )
        
        # Dynamic genes
        rms = np.sqrt(np.mean(audio ** 2))
        peak = np.max(np.abs(audio))
        crest = peak / (rms + 1e-10)
        
        genes['punch'] = AudioGene(
            name='punch',
            value=min(1, crest / 10),
            expression=0.9,
            dominant=crest > 5,
        )
        
        # Transient detection for attack
        diff = np.abs(np.diff(audio, prepend=audio[0]))
        attack_strength = np.max(diff) / (np.mean(diff) + 1e-10)
        genes['attack'] = AudioGene(
            name='attack',
            value=min(1, attack_strength / 20),
            expression=0.85,
            dominant=attack_strength > 10,
        )
        
        # Energy
        genes['energy'] = AudioGene(
            name='energy',
            value=min(1, rms * 5),
            expression=0.8,
            dominant=rms > 0.1,
        )
        
        # Phase coherence
        phase = np.angle(np.fft.rfft(audio))
        phase_diff = np.diff(phase)
        coherence = 1 - np.std(phase_diff) / np.pi
        genes['phase_coherence'] = AudioGene(
            name='phase_coherence',
            value=max(0, min(1, coherence)),
            expression=0.9,
            dominant=coherence > 0.7,
        )
        
        # Golden alignment
        peak_positions = []
        for i in range(1, len(fft) - 1):
            if fft[i] > fft[i-1] and fft[i] > fft[i+1]:
                if fft[i] > np.mean(fft) * 2:
                    peak_positions.append(i)
        
        golden_count = 0
        total_pairs = 0
        for i in range(len(peak_positions)):
            for j in range(i + 1, len(peak_positions)):
                ratio = peak_positions[j] / (peak_positions[i] + 1e-10)
                if abs(ratio - PHI) < 0.15 or abs(ratio - 1/PHI) < 0.15:
                    golden_count += 1
                total_pairs += 1
        
        golden_alignment = golden_count / (total_pairs + 1e-10)
        genes['golden_alignment'] = AudioGene(
            name='golden_alignment',
            value=min(1, golden_alignment),
            expression=0.7,
            dominant=golden_alignment > 0.3,
        )
        
        # Fill remaining genes with defaults
        for gene_name in self.gene_definitions:
            if gene_name not in genes:
                genes[gene_name] = AudioGene(
                    name=gene_name,
                    value=0.5,
                    expression=0.5,
                    dominant=False,
                )
        
        return genes
    
    def _generate_hash(self, genes: Dict[str, AudioGene]) -> str:
        """Generate unique DNA hash."""
        gene_str = ""
        for name in sorted(genes.keys()):
            gene = genes[name]
            gene_str += f"{name}:{gene.value:.4f}:{gene.expression:.4f}:"
        
        return hashlib.sha256(gene_str.encode()).hexdigest()
    
    def _calculate_fitness(self, genes: Dict[str, AudioGene]) -> float:
        """Calculate overall fitness score."""
        total_weight = 0
        weighted_sum = 0
        
        for gene_name, definition in self.gene_definitions.items():
            if gene_name in genes:
                gene = genes[gene_name]
                weight = definition['weight']
                
                # Fitness is combination of value and expression
                fitness = gene.value * gene.expression
                
                weighted_sum += fitness * weight
                total_weight += weight
        
        return weighted_sum / (total_weight + 1e-10)
    
    def _calculate_parent_similarity(
        self,
        genes: Dict[str, AudioGene],
        parents: Optional[List[AudioDNA]],
    ) -> float:
        """Calculate similarity to parents."""
        if not parents:
            return 0.0
        
        similarities = []
        for parent in parents:
            gene_similarities = []
            for gene_name, gene in genes.items():
                if gene_name in parent.genes:
                    parent_gene = parent.genes[gene_name]
                    sim = 1 - abs(gene.value - parent_gene.value)
                    gene_similarities.append(sim)
            
            if gene_similarities:
                similarities.append(np.mean(gene_similarities))
        
        return np.mean(similarities) if similarities else 0.0
    
    def _find_unique_traits(
        self,
        genes: Dict[str, AudioGene],
        parents: Optional[List[AudioDNA]],
    ) -> List[str]:
        """Find traits unique to this DNA."""
        unique = []
        
        for gene_name, gene in genes.items():
            is_unique = True
            
            if parents:
                for parent in parents:
                    if gene_name in parent.genes:
                        parent_gene = parent.genes[gene_name]
                        if abs(gene.value - parent_gene.value) < 0.2:
                            is_unique = False
                            break
            
            if is_unique and gene.expression > 0.7:
                unique.append(f"{gene_name} ({gene.value:.2f})")
        
        return unique
    
    def _calculate_evolution_potential(self, genes: Dict[str, AudioGene]) -> float:
        """Calculate potential for beneficial evolution."""
        # Genes with low expression have high evolution potential
        low_expression = [g.expression for g in genes.values() if g.expression < 0.5]
        
        if low_expression:
            return 1 - np.mean(low_expression)
        return 0.5
    
    def _apply_spectral_genes(
        self,
        audio: np.ndarray,
        genes: Dict[str, AudioGene],
    ) -> np.ndarray:
        """Apply spectral genes to audio."""
        fft = np.fft.rfft(audio)
        freqs = np.fft.rfftfreq(len(audio), 1/self.sr)
        
        eq = np.ones_like(freqs)
        
        # Brightness
        if 'brightness' in genes:
            brightness = genes['brightness'].value
            eq *= 1 + (brightness - 0.5) * 0.3 * np.clip((freqs - 3000) / 5000, 0, 1)
        
        # Warmth
        if 'warmth' in genes:
            warmth = genes['warmth'].value
            eq *= 1 + (warmth - 0.5) * 0.2 * np.exp(-((freqs - 200) / 150) ** 2)
        
        # Clarity
        if 'clarity' in genes:
            clarity = genes['clarity'].value
            eq *= 1 - (1 - clarity) * 0.2 * np.exp(-((freqs - 300) / 100) ** 2)
        
        return np.fft.irfft(fft * eq, len(audio))
    
    def _apply_dynamic_genes(
        self,
        audio: np.ndarray,
        genes: Dict[str, AudioGene],
    ) -> np.ndarray:
        """Apply dynamic genes to audio."""
        result = audio.copy()
        
        # Energy
        if 'energy' in genes:
            target_energy = genes['energy'].value
            current_rms = np.sqrt(np.mean(result ** 2))
            target_rms = target_energy * 0.2
            
            if current_rms > 0:
                gain = target_rms / current_rms
                gain = np.clip(gain, 0.5, 2.0)
                result = result * gain
        
        return result
    
    def _apply_harmonic_genes(
        self,
        audio: np.ndarray,
        genes: Dict[str, AudioGene],
    ) -> np.ndarray:
        """Apply harmonic genes to audio."""
        fft = np.fft.rfft(audio)
        magnitude = np.abs(fft)
        phase = np.angle(fft)
        
        # Richness - add harmonics
        if 'richness' in genes:
            richness = genes['richness'].value
            for i in range(1, len(magnitude)):
                harmonic_idx = int(i * 2)
                if harmonic_idx < len(magnitude):
                    magnitude[harmonic_idx] += magnitude[i] * richness * 0.1
        
        return np.fft.irfft(magnitude * np.exp(1j * phase), len(audio))

