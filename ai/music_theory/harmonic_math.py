"""
Mathematical Music Theory Engine
Group theory for chord progressions, set theory for pitch class sets,
voice leading optimization using graph theory.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np
from scipy.sparse import csgraph


# Pitch class set (12-tone equal temperament)
PITCH_CLASSES = 12

# Common chord types (pitch class sets)
CHORD_SETS = {
    "major": [0, 4, 7],
    "minor": [0, 3, 7],
    "diminished": [0, 3, 6],
    "augmented": [0, 4, 8],
    "sus4": [0, 5, 7],
    "sus2": [0, 2, 7],
    "major7": [0, 4, 7, 11],
    "minor7": [0, 3, 7, 10],
    "dominant7": [0, 4, 7, 10],
}


def pitch_class_set(chord: List[int]) -> List[int]:
    """
    Convert chord to pitch class set (mod 12).
    
    Args:
        chord: List of MIDI note numbers
        
    Returns:
        Pitch class set
    """
    return sorted(list(set([note % 12 for note in chord])))


def chord_transposition(chord: List[int], semitones: int) -> List[int]:
    """
    Transpose chord by semitones (group operation).
    
    Args:
        chord: Pitch class set
        semitones: Number of semitones to transpose
        
    Returns:
        Transposed chord
    """
    return [(pc + semitones) % 12 for pc in chord]


def chord_inversion(chord: List[int], inversion: int = 1) -> List[int]:
    """
    Invert chord.
    
    Args:
        chord: Pitch class set
        inversion: Inversion number (0 = root, 1 = first, etc.)
        
    Returns:
        Inverted chord
    """
    if inversion == 0:
        return chord
    
    # Rotate and transpose
    rotated = chord[inversion:] + chord[:inversion]
    # Transpose first note up by octave
    first = rotated[0]
    transposed = [(pc - first + 12) % 12 for pc in rotated]
    return sorted(transposed)


def compute_voice_leading_distance(
    chord1: List[int],
    chord2: List[int],
) -> float:
    """
    Compute voice leading distance using graph theory.
    
    Args:
        chord1: First chord (pitch class set)
        chord2: Second chord (pitch class set)
        
    Returns:
        Voice leading distance
    """
    # Find optimal voice leading (minimum total semitone movement)
    # Use Hungarian algorithm for optimal assignment (simplified)
    
    n1, n2 = len(chord1), len(chord2)
    
    # Create cost matrix
    cost_matrix = np.zeros((n1, n2))
    for i, pc1 in enumerate(chord1):
        for j, pc2 in enumerate(chord2):
            # Circular distance
            dist1 = abs(pc1 - pc2)
            dist2 = 12 - dist1
            cost_matrix[i, j] = min(dist1, dist2)
    
    # Greedy assignment (simplified - would use Hungarian algorithm)
    total_distance = 0.0
    used_j = set()
    
    for i in range(n1):
        best_j = None
        best_cost = float('inf')
        
        for j in range(n2):
            if j not in used_j and cost_matrix[i, j] < best_cost:
                best_cost = cost_matrix[i, j]
                best_j = j
        
        if best_j is not None:
            total_distance += best_cost
            used_j.add(best_j)
    
    return float(total_distance)


def optimize_chord_progression(
    chords: List[List[int]],
    method: str = "voice_leading",
) -> List[List[int]]:
    """
    Optimize chord progression using graph theory.
    
    Args:
        chords: List of chords (pitch class sets)
        method: Optimization method
        
    Returns:
        Optimized chord progression
    """
    if method == "voice_leading":
        # Optimize for smooth voice leading
        optimized = [chords[0]]  # Start with first chord
        
        for i in range(1, len(chords)):
            current_chord = optimized[-1]
            next_chord = chords[i]
            
            # Try all inversions/transpositions to minimize voice leading
            best_chord = next_chord
            best_distance = compute_voice_leading_distance(current_chord, next_chord)
            
            # Try inversions
            for inv in range(len(next_chord)):
                inverted = chord_inversion(next_chord, inv)
                distance = compute_voice_leading_distance(current_chord, inverted)
                if distance < best_distance:
                    best_distance = distance
                    best_chord = inverted
            
            optimized.append(best_chord)
        
        return optimized
    
    return chords


def analyze_harmonic_function(
    chord: List[int],
    key: int = 0,  # C major
) -> Dict:
    """
    Analyze harmonic function using group theory.
    
    Args:
        chord: Pitch class set
        key: Key (0 = C, 1 = C#, etc.)
        
    Returns:
        Harmonic analysis
    """
    # Major scale degrees
    major_scale = [0, 2, 4, 5, 7, 9, 11]
    scale_degrees = [(pc - key) % 12 for pc in major_scale]
    
    # Find scale degree
    root = chord[0] if len(chord) > 0 else 0
    degree = (root - key) % 12
    
    # Determine function
    if degree in [0, 4, 7]:  # I, IV, V
        function = "tonic" if degree == 0 else "subdominant" if degree == 5 else "dominant"
    else:
        function = "other"
    
    return {
        "root": int(root),
        "degree": int(degree),
        "function": function,
        "pitch_class_set": chord,
    }


def generate_optimal_progression(
    length: int = 8,
    key: int = 0,
    style: str = "functional",
) -> List[Dict]:
    """
    Generate optimal chord progression.
    
    Args:
        length: Number of chords
        key: Key
        style: Progression style
        
    Returns:
        List of chord dictionaries
    """
    if style == "functional":
        # Functional harmony: I - IV - V - I
        functions = [0, 4, 7, 0, 2, 5, 7, 0]  # I - IV - V - I - ii - V - V - I
        chords = []
        
        for degree in functions[:length]:
            root = (key + degree) % 12
            chord_type = "major" if degree in [0, 4, 7] else "minor"
            chord_pcs = [(root + offset) % 12 for offset in CHORD_SETS[chord_type]]
            chords.append({
                "root": root,
                "type": chord_type,
                "pitch_classes": chord_pcs,
            })
        
        return chords
    
    return []

