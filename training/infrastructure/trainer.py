"""
Training Infrastructure
Distributed training framework for all models.
"""

from __future__ import annotations

from typing import Dict, List, Optional, Callable, Any
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from pathlib import Path
import json
from datetime import datetime


class DistributedTrainer:
    """
    Distributed training framework.
    """
    
    def __init__(
        self,
        model: nn.Module,
        device: Optional[torch.device] = None,
        use_distributed: bool = False,
    ):
        self.model = model
        self.device = device or torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.use_distributed = use_distributed
        
        # Move model to device
        self.model.to(self.device)
        
        # Training state
        self.training_history = []
        self.best_model_state = None
        self.best_loss = float('inf')
    
    def train(
        self,
        train_loader: DataLoader,
        val_loader: Optional[DataLoader] = None,
        num_epochs: int = 100,
        learning_rate: float = 0.001,
        criterion: Optional[nn.Module] = None,
        optimizer: Optional[optim.Optimizer] = None,
        save_dir: Optional[str] = None,
    ) -> Dict:
        """
        Train model.
        
        Args:
            train_loader: Training data loader
            val_loader: Validation data loader
            num_epochs: Number of epochs
            learning_rate: Learning rate
            criterion: Loss function
            optimizer: Optimizer
            save_dir: Directory to save checkpoints
            
        Returns:
            Training history
        """
        if criterion is None:
            criterion = nn.MSELoss()
        
        if optimizer is None:
            optimizer = optim.Adam(self.model.parameters(), lr=learning_rate)
        
        if save_dir:
            Path(save_dir).mkdir(parents=True, exist_ok=True)
        
        for epoch in range(num_epochs):
            # Training phase
            train_loss = self._train_epoch(train_loader, criterion, optimizer)
            
            # Validation phase
            val_loss = None
            if val_loader:
                val_loss = self._validate_epoch(val_loader, criterion)
            
            # Record history
            epoch_history = {
                "epoch": epoch,
                "train_loss": train_loss,
                "val_loss": val_loss,
                "timestamp": datetime.now().isoformat(),
            }
            self.training_history.append(epoch_history)
            
            # Save best model
            if val_loss and val_loss < self.best_loss:
                self.best_loss = val_loss
                self.best_model_state = self.model.state_dict().copy()
                
                if save_dir:
                    self._save_checkpoint(save_dir, epoch, val_loss)
            
            # Print progress
            if epoch % 10 == 0:
                print(f"Epoch {epoch}: Train Loss = {train_loss:.4f}, Val Loss = {val_loss:.4f if val_loss else 'N/A'}")
        
        return {
            "history": self.training_history,
            "best_loss": self.best_loss,
        }
    
    def _train_epoch(
        self,
        train_loader: DataLoader,
        criterion: nn.Module,
        optimizer: optim.Optimizer,
    ) -> float:
        """Train for one epoch."""
        self.model.train()
        total_loss = 0.0
        num_batches = 0
        
        for batch_idx, (data, target) in enumerate(train_loader):
            data = data.to(self.device)
            target = target.to(self.device)
            
            # Forward pass
            optimizer.zero_grad()
            output = self.model(data)
            loss = criterion(output, target)
            
            # Backward pass
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
            num_batches += 1
        
        return total_loss / num_batches if num_batches > 0 else 0.0
    
    def _validate_epoch(
        self,
        val_loader: DataLoader,
        criterion: nn.Module,
    ) -> float:
        """Validate for one epoch."""
        self.model.eval()
        total_loss = 0.0
        num_batches = 0
        
        with torch.no_grad():
            for data, target in val_loader:
                data = data.to(self.device)
                target = target.to(self.device)
                
                output = self.model(data)
                loss = criterion(output, target)
                
                total_loss += loss.item()
                num_batches += 1
        
        return total_loss / num_batches if num_batches > 0 else 0.0
    
    def _save_checkpoint(
        self,
        save_dir: str,
        epoch: int,
        val_loss: float,
    ):
        """Save model checkpoint."""
        checkpoint = {
            "epoch": epoch,
            "model_state_dict": self.model.state_dict(),
            "val_loss": val_loss,
            "timestamp": datetime.now().isoformat(),
        }
        
        checkpoint_path = Path(save_dir) / f"checkpoint_epoch_{epoch}.pt"
        torch.save(checkpoint, checkpoint_path)
        
        # Also save best model
        best_path = Path(save_dir) / "best_model.pt"
        torch.save(checkpoint, best_path)
