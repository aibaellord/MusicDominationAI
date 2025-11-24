"""
Recursive Optimizer
Bayesian optimization with surrogate models for finding optimal mix/master parameters
"""

import random
import time
import numpy as np
from typing import Dict, Any, List, Tuple, Optional
from concurrent.futures import ThreadPoolExecutor, as_completed
import logging

try:
    from botorch.models import SingleTaskGP
    from botorch.fit import fit_gpytorch_model
    from botorch.acquisition import UpperConfidenceBound
    from botorch.optim import optimize_acqf
    from gpytorch.mlls import ExactMarginalLogLikelihood
    BOTORCH_AVAILABLE = True
except ImportError:
    BOTORCH_AVAILABLE = False
    logging.warning("BoTorch not available, using simple surrogate model")

logger = logging.getLogger(__name__)

def _hard_constraints_satisfied(config: Dict[str, Any], audio_metrics: Optional[Dict[str, Any]] = None) -> bool:
    """
    Hard constraints for optimization:
      - LUFS range: -16.0 to -12.0 dB (broadcast/streaming compliance)
      - True-peak: < -0.1 dBFS (prevent clipping)
      - Avoid extreme positive gain (proxy for true-peak overs)
      - Avoid too high ratio with high threshold (proxy for artifacts)
    """
    # Gain constraints
    mix_gain_db = float(config.get("mix_gain", 0.0))
    if mix_gain_db > 2.0:
        return False
    
    # Compression constraints
    comp_ratio = float(config.get("comp_ratio", 2.0))
    comp_thresh = float(config.get("comp_threshold", -12.0))
    if comp_ratio > 5.0 and comp_thresh > -8.0:
        return False
    
    # Audio metric constraints (if provided)
    if audio_metrics:
        lufs = audio_metrics.get("lufs")
        true_peak = audio_metrics.get("true_peak")
        
        if lufs is not None:
            if lufs < -16.0 or lufs > -12.0:
                return False
        
        if true_peak is not None:
            if true_peak >= -0.1:  # True peak must be < -0.1 dBFS
                return False
    
    return True

def _soft_penalty(config: Dict[str, Any], audio_metrics: Optional[Dict[str, Any]] = None) -> float:
    """
    Soft penalties for harshness/sibilance, instability, and emotion deviation.
    Returns penalty value (0.0 = no penalty, higher = worse).
    """
    penalty = 0.0
    
    # Parameter-based penalties
    fractal = float(config.get("fractal_eq_scale", 0.5))
    delay_fb = float(config.get("delay_feedback", 0.3))
    
    if fractal > 0.9:
        penalty += 0.1  # Too much fractal processing
    if delay_fb > 0.6:
        penalty += 0.1  # Unstable delay feedback
    
    # Audio metric penalties (if provided)
    if audio_metrics:
        harshness = audio_metrics.get("harshness", 0.0)
        sibilance = audio_metrics.get("sibilance", 0.0)
        emotion_deviation = audio_metrics.get("emotion_deviation", 0.0)
        
        # Harshness penalty (0-1 scale, >0.7 is harsh)
        if harshness > 0.7:
            penalty += 0.2 * (harshness - 0.7) / 0.3
        
        # Sibilance penalty (0-1 scale, >0.6 is sibilant)
        if sibilance > 0.6:
            penalty += 0.15 * (sibilance - 0.6) / 0.4
        
        # Emotion deviation penalty (0-1 scale, >0.3 is significant deviation)
        if emotion_deviation > 0.3:
            penalty += 0.1 * (emotion_deviation - 0.3) / 0.7
    
    return min(penalty, 1.0)  # Cap at 1.0

class Surrogate:
    """
    Surrogate model for Bayesian optimization.
    Uses Gaussian Process (GP) if BoTorch available, else simple archive-based model.
    """
    
    def __init__(self, use_gp: bool = True):
        self.archive = []  # List of (config, score) tuples
        self.use_gp = use_gp and BOTORCH_AVAILABLE
        self.gp_model = None
        self.gp_trained = False
    
    def update(self, configs: List[Dict[str, Any]], scores: List[float]):
        """Update archive with new observations"""
        for config, score in zip(configs, scores):
            self.archive.append((config, score))
        
        # Retrain GP if using it
        if self.use_gp and len(self.archive) >= 5:
            self._train_gp()
    
    def _train_gp(self):
        """Train Gaussian Process model on archive"""
        if not self.use_gp or len(self.archive) < 5:
            return
        
        try:
            # Extract features from configs
            X = []
            y = []
            for config, score in self.archive:
                x_vec = self._config_to_vector(config)
                X.append(x_vec)
                y.append(score)
            
            X = np.array(X)
            y = np.array(y).reshape(-1, 1)
            
            # Normalize
            X_mean = X.mean(axis=0)
            X_std = X.std(axis=0) + 1e-6
            X_norm = (X - X_mean) / X_std
            
            # Convert to torch tensors
            import torch
            X_tensor = torch.tensor(X_norm, dtype=torch.float32)
            y_tensor = torch.tensor(y, dtype=torch.float32)
            
            # Create and train GP
            self.gp_model = SingleTaskGP(X_tensor, y_tensor)
            mll = ExactMarginalLogLikelihood(self.gp_model.likelihood, self.gp_model)
            fit_gpytorch_model(mll)
            
            self.gp_trained = True
            self.X_mean = X_mean
            self.X_std = X_std
            
        except Exception as e:
            logger.warning(f"Error training GP: {str(e)}, falling back to simple model")
            self.use_gp = False
    
    def _config_to_vector(self, config: Dict[str, Any]) -> np.ndarray:
        """Convert config dictionary to feature vector"""
        # Extract key parameters
        vec = [
            config.get("mix_gain", 0.0),
            config.get("comp_ratio", 2.0),
            config.get("comp_threshold", -12.0),
            config.get("fractal_eq_scale", 0.5),
            config.get("reverb_wet", 0.2),
            config.get("delay_feedback", 0.3),
        ]
        return np.array(vec)
    
    def propose(self, n: int = 8) -> List[Dict[str, Any]]:
        """
        Propose new candidate configurations.
        
        Uses GP-based acquisition if available, else random sampling with archive guidance.
        """
        if self.use_gp and self.gp_trained:
            return self._propose_gp(n)
        else:
            return self._propose_random(n)
    
    def _propose_gp(self, n: int) -> List[Dict[str, Any]]:
        """Propose using GP acquisition function"""
        import torch
        
        # Define bounds (normalized)
        bounds = torch.tensor([
            [-3.0, 3.0],      # mix_gain
            [1.2, 6.0],       # comp_ratio
            [-24.0, -6.0],    # comp_threshold
            [0.0, 1.0],       # fractal_eq_scale
            [0.0, 0.5],       # reverb_wet
            [0.0, 0.8],       # delay_feedback
        ]).T
        
        # Normalize bounds
        bounds_norm = torch.tensor([
            [(-3.0 - self.X_mean[0]) / self.X_std[0], (3.0 - self.X_mean[0]) / self.X_std[0]],
            [(1.2 - self.X_mean[1]) / self.X_std[1], (6.0 - self.X_mean[1]) / self.X_std[1]],
            [(-24.0 - self.X_mean[2]) / self.X_std[2], (-6.0 - self.X_mean[2]) / self.X_std[2]],
            [(0.0 - self.X_mean[3]) / self.X_std[3], (1.0 - self.X_mean[3]) / self.X_std[3]],
            [(0.0 - self.X_mean[4]) / self.X_std[4], (0.5 - self.X_mean[4]) / self.X_std[4]],
            [(0.0 - self.X_mean[5]) / self.X_std[5], (0.8 - self.X_mean[5]) / self.X_std[5]],
        ]).T
        
        # Optimize acquisition function
        acquisition = UpperConfidenceBound(self.gp_model, beta=2.0)
        
        candidates = []
        for _ in range(n):
            try:
                candidate_norm, _ = optimize_acqf(
                    acq_function=acquisition,
                    bounds=bounds_norm,
                    q=1,
                    num_restarts=10,
                    raw_samples=100
                )
                
                # Denormalize
                candidate = candidate_norm[0].numpy() * self.X_std + self.X_mean
                
                # Convert to config
                config = {
                    "mix_gain": float(np.clip(candidate[0], -3.0, 3.0)),
                    "comp_ratio": float(np.clip(candidate[1], 1.2, 6.0)),
                    "comp_threshold": float(np.clip(candidate[2], -24.0, -6.0)),
                    "fractal_eq_scale": float(np.clip(candidate[3], 0.0, 1.0)),
                    "reverb_wet": float(np.clip(candidate[4], 0.0, 0.5)),
                    "delay_feedback": float(np.clip(candidate[5], 0.0, 0.8)),
                }
                candidates.append(config)
            except Exception as e:
                logger.warning(f"GP proposal failed: {str(e)}, using random")
                candidates.append(self._random_config())
        
        return candidates
    
    def _propose_random(self, n: int) -> List[Dict[str, Any]]:
        """Propose random configurations, potentially guided by archive"""
        candidates = []
        
        # If we have good examples, sample near them
        if len(self.archive) > 0:
            # Get top 10% of archive
            sorted_archive = sorted(self.archive, key=lambda x: x[1], reverse=True)
            top_configs = [c for c, s in sorted_archive[:max(1, len(sorted_archive) // 10)]]
            
            for _ in range(n):
                if random.random() < 0.5 and top_configs:
                    # Sample near a good config
                    base = random.choice(top_configs)
                    config = self._mutate_config(base)
                else:
                    config = self._random_config()
                candidates.append(config)
        else:
            # Pure random
            candidates = [self._random_config() for _ in range(n)]
        
        return candidates
    
    def _random_config(self) -> Dict[str, Any]:
        """Generate random configuration"""
        return {
            "mix_gain": random.uniform(-3.0, 3.0),
            "comp_ratio": random.uniform(1.2, 6.0),
            "comp_threshold": random.uniform(-24.0, -6.0),
            "fractal_eq_scale": random.uniform(0.0, 1.0),
            "reverb_wet": random.uniform(0.0, 0.5),
            "delay_feedback": random.uniform(0.0, 0.8),
        }
    
    def _mutate_config(self, base: Dict[str, Any], mutation_rate: float = 0.3) -> Dict[str, Any]:
        """Mutate a base configuration"""
        config = base.copy()
        for key in config:
            if random.random() < mutation_rate:
                if key == "mix_gain":
                    config[key] = random.uniform(-3.0, 3.0)
                elif key == "comp_ratio":
                    config[key] = random.uniform(1.2, 6.0)
                elif key == "comp_threshold":
                    config[key] = random.uniform(-24.0, -6.0)
                elif key == "fractal_eq_scale":
                    config[key] = random.uniform(0.0, 1.0)
                elif key == "reverb_wet":
                    config[key] = random.uniform(0.0, 0.5)
                elif key == "delay_feedback":
                    config[key] = random.uniform(0.0, 0.8)
        return config

def evaluate_candidate(
    config: Dict[str, Any],
    take_features: Dict[str, Dict[str, Any]],
    target_emotion: List[float]
) -> float:
    """
    Evaluate a candidate configuration.
    
    This is a placeholder - in production, this would:
    1. Apply DSP processing with the config
    2. Extract features from processed audio
    3. Compare to target emotion
    4. Compute quality/engagement score
    
    Args:
        config: Configuration dictionary
        take_features: Dictionary of take_id -> features
        target_emotion: Target emotion vector [valence, arousal, tension, clarity]
        
    Returns:
        Score in range [0, 1] (higher is better)
    """
    # Simulate processing time
    time.sleep(0.1)
    
    # Simple scoring based on config parameters + soft penalties
    # In production: render, measure LUFS/TP, harshness/sibilance, emotion deviation, etc.
    score = 0.5
    
    # Reward balanced compression
    comp_ratio = config.get("comp_ratio", 2.0)
    if 2.0 <= comp_ratio <= 4.0:
        score += 0.1
    
    # Reward appropriate gain
    mix_gain = abs(config.get("mix_gain", 0.0))
    if mix_gain < 1.0:
        score += 0.1
    
    # Soft penalty: emotion deviation (placeholder using per-take seed)
    try:
        import numpy as np
        # Use first available take's emotion as proxy
        if len(take_features) > 0:
            emo = None
            for tf in take_features.values():
                e = tf.get("emotion_seed")
                if e is not None:
                    emo = np.asarray(e, dtype=np.float32)
                    break
            if emo is not None:
                tgt = np.asarray(target_emotion, dtype=np.float32)
                emo /= (np.linalg.norm(emo) + 1e-8)
                tgt /= (np.linalg.norm(tgt) + 1e-8)
                sim = float(np.dot(emo, tgt))
                # map sim [-1,1] -> penalty [0.2,0.0]
                penalty = 0.1 * (1.0 - 0.5 * (sim + 1.0))
                score -= penalty
    except Exception:
        pass
    
    # Add some randomness to simulate real evaluation
    score += random.uniform(-0.2, 0.2)
    score = np.clip(score, 0.0, 1.0)
    
    return score

def evaluate_objectives(
    config: Dict[str, Any],
    take_features: Dict[str, Dict[str, Any]],
    target_emotion: List[float]
) -> List[float]:
    """
    Multi-objective evaluation for NSGA-II (maximize):
      1) primary score
      2) negative soft penalty (so lower penalty -> higher objective)
    """
    base = evaluate_candidate(config, take_features, target_emotion)
    soft = _soft_penalty(config)
    if not _hard_constraints_satisfied(config):
        # Infeasible => demote aggressively
        return [base * 0.1, - (soft + 1.0)]
    return [base, -soft]

def optimize(
    take_features: Dict[str, Dict[str, Any]],
    target_emotion: List[float],
    max_iters: int = 250,
    parallel: int = 8,
    initial_samples: int = 20
) -> Tuple[Dict[str, Any], float, List[Tuple[Dict[str, Any], float]]]:
    """
    Main optimization loop using Bayesian optimization.
    
    Args:
        take_features: Dictionary of take_id -> features
        target_emotion: Target emotion vector
        max_iters: Maximum number of iterations
        parallel: Number of parallel evaluations
        initial_samples: Number of random initial samples
        
    Returns:
        Tuple of (best_config, best_score)
    """
    logger.info(f"Starting optimization: {max_iters} iterations, {parallel} parallel workers")
    
    surrogate = Surrogate(use_gp=True)
    best = (None, -1.0)
    trace: List[Tuple[Dict[str, Any], float]] = []
    
    # Initial random sampling
    logger.info(f"Initial random sampling: {initial_samples} samples")
    initial_configs = [surrogate._random_config() for _ in range(initial_samples)]
    
    with ThreadPoolExecutor(max_workers=parallel) as executor:
        futures = [executor.submit(evaluate_candidate, cfg, take_features, target_emotion) 
                   for cfg in initial_configs]
        initial_scores = [f.result() for f in futures]
    
    surrogate.update(initial_configs, initial_scores)
    for cfg, sc in zip(initial_configs, initial_scores):
        trace.append((cfg, float(sc)))
    
    # Find best from initial samples
    best_idx = max(range(len(initial_scores)), key=lambda i: initial_scores[i])
    best = (initial_configs[best_idx], initial_scores[best_idx])
    logger.info(f"Initial best score: {best[1]:.4f}")
    
    # Main optimization loop
    for i in range(initial_samples, max_iters):
        # Propose candidates
        n_candidates = min(parallel, max_iters - i)
        candidates = surrogate.propose(n=n_candidates)
        
        # Evaluate in parallel
        with ThreadPoolExecutor(max_workers=parallel) as executor:
            futures = {executor.submit(evaluate_candidate, cfg, take_features, target_emotion): cfg 
                       for cfg in candidates}
            scores = []
            evaluated_configs = []
            
            for future in as_completed(futures):
                cfg = futures[future]
                try:
                    score = future.result()
                    scores.append(score)
                    evaluated_configs.append(cfg)
                except Exception as e:
                    logger.error(f"Error evaluating candidate: {str(e)}")
                    continue
        
        # Update surrogate
        if evaluated_configs:
            surrogate.update(evaluated_configs, scores)
            for cfg, sc in zip(evaluated_configs, scores):
                trace.append((cfg, float(sc)))
            
            # Update best
            idx = max(range(len(scores)), key=lambda j: scores[j])
            if scores[idx] > best[1]:
                best = (evaluated_configs[idx], scores[idx])
                logger.info(f"Iteration {i+1}/{max_iters}: New best score {best[1]:.4f}")
        
        # Progress update
        if (i + 1) % 50 == 0:
            logger.info(f"Progress: {i+1}/{max_iters} iterations, best score: {best[1]:.4f}")
    
    logger.info(f"Optimization complete. Best score: {best[1]:.4f}")
    # Optional NSGA-II refinement (short)
    try:
        from ai.optimization.genetic import nsga2_optimize
        def _obj(cfg: Dict[str, Any]) -> List[float]:
            return evaluate_objectives(cfg, take_features, target_emotion)
        best_nsga, archive = nsga2_optimize(_obj, population_size=24, generations=8)
        if best_nsga is not None:
            score_nsga = evaluate_candidate(best_nsga, take_features, target_emotion)
            trace.append((best_nsga, float(score_nsga)))
            if score_nsga > best[1] and _hard_constraints_satisfied(best_nsga):
                best = (best_nsga, score_nsga)
    except Exception as e:
        logger.warning(f"NSGA-II refinement skipped: {e}")
    return best[0], float(best[1]), trace

