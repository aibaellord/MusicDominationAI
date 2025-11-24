"""
Quantum Harmony Engine
Probabilistic composition using Hidden-Markov-Model + Transformer
for chord probability fields with controlled randomness.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np
import torch
import torch.nn as nn
from scipy.stats import entropy


# Chord vocabulary (simplified - can be extended)
CHORD_VOCAB = [
    "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B",
    "Cm", "C#m", "Dm", "D#m", "Em", "Fm", "F#m", "Gm", "G#m", "Am", "A#m", "Bm",
    "C7", "C#7", "D7", "D#7", "E7", "F7", "F#7", "G7", "G#7", "A7", "A#7", "B7",
    "Csus4", "Dsus4", "Esus4", "Fsus4", "Gsus4", "Asus4",
    "Csus2", "Dsus2", "Esus2", "Fsus2", "Gsus2", "Asus2",
]

CHORD_TO_ID = {chord: i for i, chord in enumerate(CHORD_VOCAB)}
ID_TO_CHORD = {i: chord for i, chord in enumerate(CHORD_VOCAB)}


class ChordHMM(nn.Module):
    """
    Hidden-Markov-Model for chord progressions.
    """
    
    def __init__(self, n_states: int = len(CHORD_VOCAB), n_observations: int = 12):
        super().__init__()
        self.n_states = n_states
        self.n_observations = n_observations
        
        # Transition matrix (state -> state)
        self.transition = nn.Parameter(torch.randn(n_states, n_states))
        
        # Emission matrix (state -> observation)
        self.emission = nn.Parameter(torch.randn(n_states, n_observations))
        
        # Initial state distribution
        self.initial = nn.Parameter(torch.randn(n_states))
    
    def forward(self, observations: torch.Tensor) -> torch.Tensor:
        """
        Forward pass: compute log probability of observations.
        
        Args:
            observations: [seq_len, n_observations] or [batch, seq_len, n_observations]
            
        Returns:
            Log probabilities
        """
        if observations.dim() == 2:
            observations = observations.unsqueeze(0)
        
        batch_size, seq_len, _ = observations.shape
        
        # Normalize
        transition_log = torch.log_softmax(self.transition, dim=1)
        emission_log = torch.log_softmax(self.emission, dim=1)
        initial_log = torch.log_softmax(self.initial, dim=0)
        
        # Viterbi algorithm (simplified)
        # For now, return emission probabilities
        log_probs = []
        for t in range(seq_len):
            obs = observations[:, t, :]  # [batch, n_observations]
            # Compute emission probabilities
            log_emit = emission_log.unsqueeze(0)  # [1, n_states, n_observations]
            log_probs_t = torch.logsumexp(
                log_emit + obs.unsqueeze(1), dim=2
            )  # [batch, n_states]
            log_probs.append(log_probs_t)
        
        return torch.stack(log_probs, dim=1)  # [batch, seq_len, n_states]


class HarmonyTransformer(nn.Module):
    """
    Transformer for chord probability fields with attention.
    """
    
    def __init__(
        self,
        d_model: int = 128,
        nhead: int = 8,
        num_layers: int = 4,
        vocab_size: int = len(CHORD_VOCAB),
    ):
        super().__init__()
        self.d_model = d_model
        self.vocab_size = vocab_size
        
        # Embedding
        self.embedding = nn.Embedding(vocab_size, d_model)
        
        # Positional encoding
        self.pos_encoding = nn.Parameter(torch.randn(1000, d_model))
        
        # Transformer encoder
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=d_model,
            nhead=nhead,
            dim_feedforward=d_model * 4,
            dropout=0.1,
            batch_first=True,
        )
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=num_layers)
        
        # Output projection
        self.output = nn.Linear(d_model, vocab_size)
    
    def forward(self, chord_ids: torch.Tensor) -> torch.Tensor:
        """
        Forward pass: predict next chord probabilities.
        
        Args:
            chord_ids: [batch, seq_len] chord indices
            
        Returns:
            [batch, seq_len, vocab_size] probability distributions
        """
        batch_size, seq_len = chord_ids.shape
        
        # Embed
        x = self.embedding(chord_ids)  # [batch, seq_len, d_model]
        
        # Add positional encoding
        pos = self.pos_encoding[:seq_len, :].unsqueeze(0)
        x = x + pos
        
        # Transformer
        x = self.transformer(x)  # [batch, seq_len, d_model]
        
        # Output probabilities
        logits = self.output(x)  # [batch, seq_len, vocab_size]
        probs = torch.softmax(logits, dim=-1)
        
        return probs


class QuantumHarmonyEngine:
    """
    Quantum Harmony Engine combining HMM and Transformer for probabilistic composition.
    """
    
    def __init__(
        self,
        harmony_uncertainty: float = 0.5,
        device: str = "cpu",
    ):
        self.harmony_uncertainty = harmony_uncertainty
        self.device = device
        
        # Initialize models
        self.hmm = ChordHMM().to(device)
        self.transformer = HarmonyTransformer().to(device)
        
        # Emotion context (valence, arousal, tension)
        self.emotion_context = np.array([0.5, 0.5, 0.5])
    
    def set_emotion_context(self, valence: float, arousal: float, tension: float):
        """Set emotion context for harmony generation."""
        self.emotion_context = np.array([valence, arousal, tension])
    
    def set_listener_archetype(self, archetype: str):
        """Set listener archetype (affects chord preferences)."""
        # Map archetype to emotion preferences
        archetype_map = {
            "young_adult": [0.7, 0.8, 0.6],
            "adult": [0.5, 0.6, 0.5],
            "mature": [0.4, 0.4, 0.3],
            "professional": [0.5, 0.5, 0.5],
            "bass_lover": [0.6, 0.7, 0.4],
            "clarity_seeker": [0.5, 0.5, 0.6],
        }
        if archetype in archetype_map:
            self.emotion_context = np.array(archetype_map[archetype])
    
    def compute_chord_probabilities(
        self,
        previous_chords: List[str],
        emotion: Optional[np.ndarray] = None,
    ) -> np.ndarray:
        """
        Compute chord probability field given context.
        
        Args:
            previous_chords: List of previous chord names
            emotion: Optional emotion vector [valence, arousal, tension]
            
        Returns:
            Probability distribution over chords [vocab_size]
        """
        if emotion is None:
            emotion = self.emotion_context
        
        # Convert chords to IDs
        chord_ids = [CHORD_TO_ID.get(c, 0) for c in previous_chords[-8:]]  # Last 8 chords
        if len(chord_ids) == 0:
            chord_ids = [0]  # Default to C
        
        # Pad to fixed length
        while len(chord_ids) < 8:
            chord_ids = [0] + chord_ids
        
        # Convert to tensor
        chord_tensor = torch.tensor([chord_ids], dtype=torch.long).to(self.device)
        
        # Get transformer predictions
        with torch.no_grad():
            probs = self.transformer(chord_tensor)  # [1, 8, vocab_size]
            next_probs = probs[0, -1, :].cpu().numpy()  # [vocab_size]
        
        # Apply emotion modulation
        # Higher valence -> more major chords
        # Higher arousal -> more complex chords (7ths, sus)
        # Higher tension -> more minor/dissonant chords
        
        emotion_mod = np.ones(len(CHORD_VOCAB), dtype=np.float32)
        
        for i, chord in enumerate(CHORD_VOCAB):
            # Major vs minor
            if "m" in chord:
                # Minor: increase with tension, decrease with valence
                emotion_mod[i] *= (1.0 + emotion[2] * 0.5) * (1.0 - emotion[0] * 0.3)
            else:
                # Major: increase with valence, decrease with tension
                emotion_mod[i] *= (1.0 + emotion[0] * 0.5) * (1.0 - emotion[2] * 0.3)
            
            # Complex chords (7ths, sus) increase with arousal
            if "7" in chord or "sus" in chord:
                emotion_mod[i] *= (1.0 + emotion[1] * 0.4)
        
        # Apply modulation
        next_probs = next_probs * emotion_mod
        next_probs = next_probs / (np.sum(next_probs) + 1e-12)
        
        # Apply uncertainty (quantum-like randomness)
        if self.harmony_uncertainty > 0:
            # Add uniform noise proportional to uncertainty
            uniform = np.ones(len(CHORD_VOCAB)) / len(CHORD_VOCAB)
            next_probs = (
                (1.0 - self.harmony_uncertainty) * next_probs
                + self.harmony_uncertainty * uniform
            )
            next_probs = next_probs / (np.sum(next_probs) + 1e-12)
        
        return next_probs
    
    def sample_chord(
        self,
        previous_chords: List[str],
        emotion: Optional[np.ndarray] = None,
        temperature: float = 1.0,
    ) -> str:
        """
        Sample next chord from probability distribution.
        
        Args:
            previous_chords: List of previous chord names
            emotion: Optional emotion vector
            temperature: Sampling temperature (higher = more random)
            
        Returns:
            Chord name
        """
        probs = self.compute_chord_probabilities(previous_chords, emotion)
        
        # Apply temperature
        if temperature != 1.0:
            probs = probs ** (1.0 / temperature)
            probs = probs / (np.sum(probs) + 1e-12)
        
        # Sample
        chord_id = np.random.choice(len(CHORD_VOCAB), p=probs)
        return ID_TO_CHORD[chord_id]
    
    def generate_progression(
        self,
        length: int = 8,
        emotion: Optional[np.ndarray] = None,
        temperature: float = 1.0,
    ) -> List[str]:
        """
        Generate chord progression.
        
        Args:
            length: Number of chords
            emotion: Optional emotion vector
            temperature: Sampling temperature
            
        Returns:
            List of chord names
        """
        progression = []
        
        for _ in range(length):
            chord = self.sample_chord(progression, emotion, temperature)
            progression.append(chord)
        
        return progression
    
    def collapse_to_midi(
        self,
        progression: List[str],
        root_note: int = 60,  # C4
        duration: float = 1.0,  # seconds per chord
    ) -> List[Dict]:
        """
        Collapse chord progression to MIDI representation.
        
        Args:
            progression: List of chord names
            root_note: MIDI note for root (C4 = 60)
            duration: Duration per chord in seconds
            
        Returns:
            List of MIDI events: [{"note": int, "velocity": int, "time": float}]
        """
        # Chord to MIDI notes mapping (simplified)
        chord_intervals = {
            "": [0, 4, 7],  # Major triad
            "m": [0, 3, 7],  # Minor triad
            "7": [0, 4, 7, 10],  # Dominant 7th
            "sus4": [0, 5, 7],  # Sus4
            "sus2": [0, 2, 7],  # Sus2
        }
        
        midi_events = []
        current_time = 0.0
        
        for chord in progression:
            # Parse chord
            root = chord[0]
            if len(chord) > 1 and chord[1] == "#":
                root = chord[:2]
                suffix = chord[2:]
            else:
                suffix = chord[1:] if len(chord) > 1 else ""
            
            # Get root MIDI note
            note_names = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
            root_idx = note_names.index(root)
            root_midi = root_note + root_idx
            
            # Get intervals
            intervals = chord_intervals.get(suffix, [0, 4, 7])
            
            # Generate MIDI notes
            for interval in intervals:
                note = root_midi + interval
                if note < 128:  # Valid MIDI range
                    midi_events.append({
                        "note": note,
                        "velocity": 80,
                        "time": current_time,
                        "duration": duration,
                    })
            
            current_time += duration
        
        return midi_events

