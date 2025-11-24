"""
Utility functions for AI module
File I/O, feature storage, and helper functions
"""

import h5py
import os
import numpy as np
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

# Base directory for feature storage
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
FEATURES_DIR = os.path.join(BASE_DIR, "data", "features")
CACHE_DIR = os.path.join(BASE_DIR, "data", "cache")
os.makedirs(FEATURES_DIR, exist_ok=True)
os.makedirs(CACHE_DIR, exist_ok=True)

def get_cache_dir() -> str:
    """Get the cache directory path"""
    return CACHE_DIR

def save_features_hdf5(take_id: str, features: Dict[str, Any]) -> str:
    """
    Save features to HDF5 file.
    
    Args:
        take_id: Unique identifier for the take
        features: Dictionary of features to save
        
    Returns:
        Path to saved file
    """
    filepath = os.path.join(FEATURES_DIR, f"{take_id}.h5")
    
    try:
        with h5py.File(filepath, "w") as f:
            for key, value in features.items():
                try:
                    if isinstance(value, np.ndarray):
                        f.create_dataset(key, data=value, compression='gzip')
                    elif isinstance(value, (list, tuple)):
                        # Convert to numpy array
                        arr = np.array(value)
                        f.create_dataset(key, data=arr, compression='gzip')
                    elif isinstance(value, (int, float, str)):
                        # Store as attribute or scalar dataset
                        f.attrs[key] = value
                    else:
                        # Try to convert to string
                        f.attrs[key] = str(value)
                except Exception as e:
                    logger.warning(f"Could not save feature '{key}': {str(e)}")
                    continue
        
        logger.info(f"Saved features for {take_id} to {filepath}")
        return filepath
    
    except Exception as e:
        logger.error(f"Error saving features for {take_id}: {str(e)}")
        raise

def load_features_hdf5(take_id: str) -> Dict[str, Any]:
    """
    Load features from HDF5 file.
    
    Args:
        take_id: Unique identifier for the take
        
    Returns:
        Dictionary of features
    """
    filepath = os.path.join(FEATURES_DIR, f"{take_id}.h5")
    
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Features file not found: {filepath}")
    
    features = {}
    
    try:
        with h5py.File(filepath, "r") as f:
            # Load datasets
            for key in f.keys():
                features[key] = f[key][()]
            
            # Load attributes
            for key in f.attrs.keys():
                features[key] = f.attrs[key]
        
        return features
    
    except Exception as e:
        logger.error(f"Error loading features for {take_id}: {str(e)}")
        raise

def feature_exists(take_id: str) -> bool:
    """Check if features file exists for a take"""
    filepath = os.path.join(FEATURES_DIR, f"{take_id}.h5")
    return os.path.exists(filepath)

def delete_features(take_id: str) -> bool:
    """Delete features file for a take"""
    filepath = os.path.join(FEATURES_DIR, f"{take_id}.h5")
    try:
        if os.path.exists(filepath):
            os.remove(filepath)
            return True
        return False
    except Exception as e:
        logger.error(f"Error deleting features for {take_id}: {str(e)}")
        return False

def update_feature_attrs(take_id: str, attrs: Dict[str, Any]) -> bool:
    """
    Update HDF5 attributes for a stored feature file (for caching predictions/metadata).
    """
    filepath = os.path.join(FEATURES_DIR, f"{take_id}.h5")
    if not os.path.exists(filepath):
        return False
    try:
        with h5py.File(filepath, "a") as f:
            for k, v in attrs.items():
                try:
                    if isinstance(v, (int, float, str)):
                        f.attrs[k] = v
                    else:
                        # store as string as a safe fallback
                        f.attrs[k] = str(v)
                except Exception as e:
                    logger.warning(f"Could not write attr '{k}': {e}")
                    continue
        return True
    except Exception as e:
        logger.error(f"Error updating attrs for {take_id}: {e}")
        return False

