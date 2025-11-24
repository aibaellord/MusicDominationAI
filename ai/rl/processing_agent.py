"""
Reinforcement Learning for Processing - Self-Improving System
Learn optimal processing strategies through trial and error.
"""

from __future__ import annotations

from typing import Dict, Any, List, Optional, Tuple
import numpy as np
import torch
import torch.nn as nn
import torch.optim as optim
from collections import deque
import random


class ProcessingPolicyNetwork(nn.Module):
    """
    Policy network for processing decisions.
    Outputs probability distribution over processing actions.
    """
    
    def __init__(
        self,
        state_dim: int = 128,
        action_dim: int = 20,
        hidden_dims: List[int] = [256, 128, 64],
    ):
        super().__init__()
        self.state_dim = state_dim
        self.action_dim = action_dim
        
        # Build network
        layers = []
        prev_dim = state_dim
        for hidden_dim in hidden_dims:
            layers.append(nn.Linear(prev_dim, hidden_dim))
            layers.append(nn.ReLU())
            prev_dim = hidden_dim
        
        # Output: action probabilities
        layers.append(nn.Linear(prev_dim, action_dim))
        layers.append(nn.Softmax(dim=-1))
        
        self.network = nn.Sequential(*layers)
    
    def forward(self, state: torch.Tensor) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            state: [batch, state_dim] state representation
            
        Returns:
            [batch, action_dim] action probabilities
        """
        return self.network(state)
    
    def select_action(self, state: torch.Tensor, explore: bool = True) -> int:
        """
        Select action from policy.
        
        Args:
            state: [state_dim] state representation
            explore: Whether to explore (sample) or exploit (greedy)
            
        Returns:
            Action index
        """
        with torch.no_grad():
            probs = self.forward(state.unsqueeze(0))[0]
            
            if explore:
                # Sample from distribution
                action = torch.multinomial(probs, 1).item()
            else:
                # Greedy: select highest probability
                action = torch.argmax(probs).item()
            
            return action


class ProcessingValueNetwork(nn.Module):
    """
    Value network for estimating state values.
    """
    
    def __init__(
        self,
        state_dim: int = 128,
        hidden_dims: List[int] = [256, 128, 64],
    ):
        super().__init__()
        self.state_dim = state_dim
        
        # Build network
        layers = []
        prev_dim = state_dim
        for hidden_dim in hidden_dims:
            layers.append(nn.Linear(prev_dim, hidden_dim))
            layers.append(nn.ReLU())
            prev_dim = hidden_dim
        
        # Output: state value
        layers.append(nn.Linear(prev_dim, 1))
        
        self.network = nn.Sequential(*layers)
    
    def forward(self, state: torch.Tensor) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            state: [batch, state_dim] state representation
            
        Returns:
            [batch, 1] state values
        """
        return self.network(state)


class ReplayBuffer:
    """Experience replay buffer for RL training"""
    
    def __init__(self, capacity: int = 10000):
        self.buffer = deque(maxlen=capacity)
    
    def push(self, state: np.ndarray, action: int, reward: float, next_state: np.ndarray, done: bool):
        """Add experience to buffer"""
        self.buffer.append((state, action, reward, next_state, done))
    
    def sample(self, batch_size: int) -> List[Tuple]:
        """Sample batch of experiences"""
        return random.sample(self.buffer, min(batch_size, len(self.buffer)))
    
    def __len__(self) -> int:
        return len(self.buffer)


class ProcessingRLAgent:
    """
    Reinforcement learning agent for processing decisions.
    Uses Actor-Critic (A2C) algorithm.
    """
    
    def __init__(
        self,
        state_dim: int = 128,
        action_dim: int = 20,
        lr: float = 0.001,
        gamma: float = 0.99,
        device: Optional[str] = None,
    ):
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.gamma = gamma
        
        # Networks
        self.policy = ProcessingPolicyNetwork(state_dim, action_dim).to(self.device)
        self.value = ProcessingValueNetwork(state_dim).to(self.device)
        
        # Optimizers
        self.policy_optimizer = optim.Adam(self.policy.parameters(), lr=lr)
        self.value_optimizer = optim.Adam(self.value.parameters(), lr=lr)
        
        # Replay buffer
        self.replay_buffer = ReplayBuffer()
        
        # Training stats
        self.training_step = 0
    
    def select_action(self, state: np.ndarray, explore: bool = True) -> int:
        """
        Select action given state.
        
        Args:
            state: State representation
            explore: Whether to explore
            
        Returns:
            Action index
        """
        state_tensor = torch.from_numpy(state).float().to(self.device)
        return self.policy.select_action(state_tensor, explore=explore)
    
    def update(self, batch_size: int = 32):
        """
        Update networks from replay buffer.
        
        Args:
            batch_size: Batch size for training
        """
        if len(self.replay_buffer) < batch_size:
            return
        
        # Sample batch
        batch = self.replay_buffer.sample(batch_size)
        
        states = torch.stack([torch.from_numpy(s).float() for s, _, _, _, _ in batch]).to(self.device)
        actions = torch.tensor([a for _, a, _, _, _ in batch], dtype=torch.long).to(self.device)
        rewards = torch.tensor([r for _, _, r, _, _ in batch], dtype=torch.float).to(self.device)
        next_states = torch.stack([torch.from_numpy(ns).float() for _, _, _, ns, _ in batch]).to(self.device)
        dones = torch.tensor([d for _, _, _, _, d in batch], dtype=torch.float).to(self.device)
        
        # Compute returns
        with torch.no_grad():
            next_values = self.value(next_states).squeeze()
            returns = rewards + self.gamma * next_values * (1 - dones)
        
        # Current values
        values = self.value(states).squeeze()
        
        # Value loss
        value_loss = nn.MSELoss()(values, returns)
        
        # Policy loss (A2C)
        action_probs = self.policy(states)
        log_probs = torch.log(action_probs + 1e-10)
        selected_log_probs = log_probs.gather(1, actions.unsqueeze(1)).squeeze()
        
        advantages = returns - values.detach()
        policy_loss = -(selected_log_probs * advantages).mean()
        
        # Update networks
        self.value_optimizer.zero_grad()
        value_loss.backward()
        self.value_optimizer.step()
        
        self.policy_optimizer.zero_grad()
        policy_loss.backward()
        self.policy_optimizer.step()
        
        self.training_step += 1
    
    def save(self, path: str):
        """Save agent"""
        torch.save({
            'policy': self.policy.state_dict(),
            'value': self.value.state_dict(),
            'training_step': self.training_step,
        }, path)
    
    def load(self, path: str):
        """Load agent"""
        checkpoint = torch.load(path, map_location=self.device)
        self.policy.load_state_dict(checkpoint['policy'])
        self.value.load_state_dict(checkpoint['value'])
        self.training_step = checkpoint.get('training_step', 0)


class ProcessingEnvironment:
    """
    Environment for RL training.
    Simulates audio processing and returns rewards.
    """
    
    def __init__(self, audio_features: Dict[str, Any], target_emotion: List[float]):
        self.audio_features = audio_features
        self.target_emotion = np.array(target_emotion, dtype=np.float32)
        self.current_state = self._extract_state(audio_features)
        self.done = False
    
    def _extract_state(self, features: Dict[str, Any]) -> np.ndarray:
        """Extract state representation from features"""
        # Combine various features into state vector
        state = []
        
        # Quality score
        state.append(features.get('quality_score', 0.5))
        
        # Emotion vector
        emotion = features.get('emotion_seed', [0.5, 0.5, 0.5, 0.5])
        if isinstance(emotion, list):
            state.extend(emotion)
        else:
            state.extend(emotion.flatten()[:4])
        
        # Spectral features (simplified)
        state.append(features.get('spectral_centroid', 0.0) / 10000.0)
        state.append(features.get('spectral_rolloff', 0.0) / 10000.0)
        
        # Pad or truncate to fixed size
        state_dim = 128
        state_array = np.array(state, dtype=np.float32)
        if len(state_array) < state_dim:
            state_array = np.pad(state_array, (0, state_dim - len(state_array)))
        else:
            state_array = state_array[:state_dim]
        
        return state_array
    
    def step(self, action: int) -> Tuple[np.ndarray, float, bool]:
        """
        Execute action and return next state, reward, done.
        
        Args:
            action: Action index
            
        Returns:
            (next_state, reward, done)
        """
        # Simulate processing (simplified)
        # In production, would actually apply processing
        
        # Compute reward based on how well action improves quality/emotion
        # Simplified reward function
        reward = 0.0
        
        # Reward for quality improvement
        quality = self.audio_features.get('quality_score', 0.5)
        reward += quality * 0.5
        
        # Reward for emotion match
        emotion = self.audio_features.get('emotion_seed', [0.5, 0.5, 0.5, 0.5])
        if isinstance(emotion, list):
            emotion = np.array(emotion)
        emotion_match = 1.0 - np.mean(np.abs(emotion - self.target_emotion))
        reward += emotion_match * 0.5
        
        # Action-specific rewards (simplified)
        reward += random.uniform(-0.1, 0.1)  # Simulate action effect
        
        # Next state (simplified - would update based on processing)
        next_state = self.current_state.copy()
        next_state += np.random.normal(0, 0.01, size=next_state.shape)  # Simulate state change
        
        self.current_state = next_state
        self.done = True  # Single-step episode for now
        
        return next_state, reward, self.done
    
    def reset(self) -> np.ndarray:
        """Reset environment"""
        self.current_state = self._extract_state(self.audio_features)
        self.done = False
        return self.current_state

