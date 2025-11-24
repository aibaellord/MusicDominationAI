"""
Data Loading Infrastructure
Efficient data loading for training.
"""

from __future__ import annotations

from typing import List, Tuple, Optional, Callable
import numpy as np
import torch
from torch.utils.data import Dataset, DataLoader
from pathlib import Path
import soundfile as sf


class AudioDataset(Dataset):
    """
    Dataset for audio training data.
    """
    
    def __init__(
        self,
        audio_files: List[str],
        transform: Optional[Callable] = None,
        target_transform: Optional[Callable] = None,
    ):
        self.audio_files = audio_files
        self.transform = transform
        self.target_transform = target_transform
    
    def __len__(self) -> int:
        return len(self.audio_files)
    
    def __getitem__(self, idx: int) -> Tuple[torch.Tensor, torch.Tensor]:
        """Get item from dataset."""
        audio_file = self.audio_files[idx]
        
        # Load audio
        audio, sr = sf.read(audio_file, dtype='float32')
        
        # Convert to tensor
        audio_tensor = torch.from_numpy(audio).float()
        
        # Apply transforms
        if self.transform:
            audio_tensor = self.transform(audio_tensor)
        
        # For now, target is same as input (would be different for supervised learning)
        target = audio_tensor.clone()
        if self.target_transform:
            target = self.target_transform(target)
        
        return audio_tensor, target


class DataLoaderFactory:
    """
    Factory for creating data loaders.
    """
    
    @staticmethod
    def create_loader(
        audio_files: List[str],
        batch_size: int = 32,
        shuffle: bool = True,
        num_workers: int = 4,
        transform: Optional[Callable] = None,
    ) -> DataLoader:
        """
        Create data loader.
        
        Args:
            audio_files: List of audio file paths
            batch_size: Batch size
            shuffle: Whether to shuffle
            num_workers: Number of worker processes
            transform: Optional transform function
            
        Returns:
            DataLoader
        """
        dataset = AudioDataset(audio_files, transform=transform)
        
        loader = DataLoader(
            dataset,
            batch_size=batch_size,
            shuffle=shuffle,
            num_workers=num_workers,
            pin_memory=True,  # Faster GPU transfer
        )
        
        return loader








