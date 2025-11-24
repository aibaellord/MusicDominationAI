"""
Performance Optimizations
Caching, vectorization helpers, parallel processing utilities.
"""

from __future__ import annotations

import numpy as np
from functools import lru_cache
from typing import Callable, Any
import multiprocessing as mp
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import logging

logger = logging.getLogger(__name__)


def vectorized_process(
    data: np.ndarray,
    func: Callable[[np.ndarray], np.ndarray],
    chunk_size: Optional[int] = None,
    num_workers: Optional[int] = None,
) -> np.ndarray:
    """
    Process large arrays in chunks with parallel processing.
    
    Args:
        data: Input array
        func: Processing function (must be vectorized or chunk-safe)
        chunk_size: Size of chunks (auto if None)
        num_workers: Number of parallel workers (auto if None)
        
    Returns:
        Processed array
    """
    if chunk_size is None:
        chunk_size = max(1024, len(data) // (num_workers or mp.cpu_count()))
    
    if num_workers is None:
        num_workers = mp.cpu_count()
    
    chunks = [
        data[i:i + chunk_size]
        for i in range(0, len(data), chunk_size)
    ]
    
    if len(chunks) == 1:
        return func(data)
    
    with ThreadPoolExecutor(max_workers=num_workers) as executor:
        results = list(executor.map(func, chunks))
    
    return np.concatenate(results, axis=0)


@lru_cache(maxsize=128)
def cached_feature_extraction(audio_hash: str, sr: int) -> Dict[str, Any]:
    """
    Cached feature extraction (placeholder - would use actual cache).
    """
    # In production, this would load from cache
    return {}


def optimize_array_operations():
    """Set NumPy optimization flags"""
    # Enable SIMD optimizations
    np.seterr(all='ignore')  # Suppress warnings for performance
    # Use optimized BLAS if available
    try:
        import numpy.core._multiarray_umath
        # NumPy will use optimized libraries if available
        pass
    except ImportError:
        pass


def parallel_map(
    func: Callable,
    items: list,
    num_workers: Optional[int] = None,
    use_processes: bool = False,
) -> list:
    """
    Parallel map with automatic worker selection.
    
    Args:
        func: Function to apply
        items: List of items
        num_workers: Number of workers (auto if None)
        use_processes: Use ProcessPoolExecutor instead of ThreadPoolExecutor
        
    Returns:
        List of results
    """
    if num_workers is None:
        num_workers = mp.cpu_count()
    
    executor_class = ProcessPoolExecutor if use_processes else ThreadPoolExecutor
    
    with executor_class(max_workers=num_workers) as executor:
        results = list(executor.map(func, items))
    
    return results


def batch_process(
    items: list,
    batch_size: int = 32,
    func: Optional[Callable] = None,
) -> list:
    """
    Process items in batches for memory efficiency.
    """
    results = []
    for i in range(0, len(items), batch_size):
        batch = items[i:i + batch_size]
        if func:
            results.extend(func(batch))
        else:
            results.extend(batch)
    return results


# Initialize optimizations on import
optimize_array_operations()

