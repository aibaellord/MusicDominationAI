"""
Demo Script
Quick end-to-end demonstration of AuroraMaximus pipeline
"""

import sys
import os
import argparse
import logging

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from ai.feature_extraction import preprocess_and_extract
from ai.recursive_optimizer import optimize
from ai.utils import save_features_hdf5, load_features_hdf5

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def demo_local(filepath: str, max_iterations: int = 50):
    """
    Run a local demo of the AuroraMaximus pipeline.
    
    Args:
        filepath: Path to audio file
        max_iterations: Number of optimization iterations
    """
    logger.info(f"Starting AuroraMaximus demo with file: {filepath}")
    
    if not os.path.exists(filepath):
        logger.error(f"File not found: {filepath}")
        return
    
    # Step 1: Feature extraction
    logger.info("Step 1: Feature extraction...")
    take_id = "demo_take"
    features = preprocess_and_extract(filepath, take_id)
    logger.info(f"Features extracted: {list(features.keys())}")
    logger.info(f"Quality score: {features.get('quality_score', 'N/A'):.3f}")
    logger.info(f"Emotion vector: {features.get('emotion_seed', 'N/A')}")
    
    # Save features
    save_features_hdf5(take_id, features)
    logger.info("Features saved to HDF5")
    
    # Step 2: Optimization
    logger.info("Step 2: Starting optimization...")
    take_features = {take_id: features}
    target_emotion = [0.6, 0.7, 0.4, 0.8]  # [valence, arousal, tension, clarity]
    
    best_config, best_score = optimize(
        take_features=take_features,
        target_emotion=target_emotion,
        max_iters=max_iterations,
        parallel=4
    )
    
    logger.info(f"Optimization complete!")
    logger.info(f"Best score: {best_score:.4f}")
    logger.info(f"Best config: {best_config}")
    
    # Step 3: Summary
    logger.info("\n" + "="*50)
    logger.info("DEMO SUMMARY")
    logger.info("="*50)
    logger.info(f"Input file: {filepath}")
    logger.info(f"Quality score: {features.get('quality_score', 0):.3f}")
    logger.info(f"Emotion: {features.get('emotion_seed', [])}")
    logger.info(f"Optimization iterations: {max_iterations}")
    logger.info(f"Best configuration found with score: {best_score:.4f}")
    logger.info("="*50)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AuroraMaximus Demo")
    parser.add_argument("filepath", help="Path to audio file")
    parser.add_argument(
        "--iterations",
        type=int,
        default=50,
        help="Number of optimization iterations (default: 50)"
    )
    
    args = parser.parse_args()
    
    demo_local(args.filepath, max_iterations=args.iterations)

