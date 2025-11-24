"""
Advanced Optimization Algorithms
Beyond quantum: Simulated annealing, particle swarm, ant colony, genetic algorithms.
Best global optimization for any problem.
"""

from __future__ import annotations

import random
from typing import Callable, Dict, List, Optional, Tuple

import numpy as np


def simulated_annealing(
    objective_func: Callable,
    initial_params: Dict,
    bounds: Dict,
    max_iterations: int = 1000,
    initial_temp: float = 100.0,
    cooling_rate: float = 0.95,
) -> Tuple[Dict, float]:
    """
    Simulated annealing with adaptive cooling.
    
    Args:
        objective_func: Objective function to minimize
        initial_params: Initial parameters
        bounds: Parameter bounds
        max_iterations: Maximum iterations
        initial_temp: Initial temperature
        cooling_rate: Cooling rate
        
    Returns:
        (best_params, best_score)
    """
    current_params = initial_params.copy()
    current_score = objective_func(current_params)
    
    best_params = current_params.copy()
    best_score = current_score
    
    temperature = initial_temp
    
    for iteration in range(max_iterations):
        # Generate neighbor
        neighbor_params = current_params.copy()
        
        # Perturb one parameter
        param_name = random.choice(list(bounds.keys()))
        if param_name in bounds:
            min_val, max_val = bounds[param_name]
            current_val = neighbor_params.get(param_name, (min_val + max_val) / 2.0)
            
            # Random walk
            step_size = (max_val - min_val) * 0.1 * temperature / initial_temp
            neighbor_val = current_val + random.gauss(0, step_size)
            neighbor_val = np.clip(neighbor_val, min_val, max_val)
            
            neighbor_params[param_name] = neighbor_val
        
        # Evaluate neighbor
        neighbor_score = objective_func(neighbor_params)
        
        # Accept or reject
        delta = neighbor_score - current_score
        
        if delta < 0 or random.random() < np.exp(-delta / temperature):
            current_params = neighbor_params
            current_score = neighbor_score
            
            if current_score < best_score:
                best_params = current_params.copy()
                best_score = current_score
        
        # Cool down
        temperature *= cooling_rate
    
    return best_params, best_score


def particle_swarm_optimization(
    objective_func: Callable,
    bounds: Dict,
    n_particles: int = 30,
    max_iterations: int = 1000,
    w: float = 0.7,  # Inertia weight
    c1: float = 1.5,  # Cognitive coefficient
    c2: float = 1.5,  # Social coefficient
    constriction: float = 0.729,  # Constriction factor
) -> Tuple[Dict, float]:
    """
    Particle swarm optimization with constriction.
    
    Args:
        objective_func: Objective function to minimize
        bounds: Parameter bounds
        n_particles: Number of particles
        max_iterations: Maximum iterations
        w: Inertia weight
        c1: Cognitive coefficient
        c2: Social coefficient
        constriction: Constriction factor
        
    Returns:
        (best_params, best_score)
    """
    # Initialize particles
    particles = []
    velocities = []
    personal_best = []
    personal_best_scores = []
    
    for _ in range(n_particles):
        # Random position
        position = {}
        velocity = {}
        
        for param_name, (min_val, max_val) in bounds.items():
            position[param_name] = random.uniform(min_val, max_val)
            velocity[param_name] = random.uniform(-(max_val - min_val), max_val - min_val) * 0.1
        
        particles.append(position)
        velocities.append(velocity)
        
        # Evaluate
        score = objective_func(position)
        personal_best.append(position.copy())
        personal_best_scores.append(score)
    
    # Global best
    global_best_idx = np.argmin(personal_best_scores)
    global_best = personal_best[global_best_idx].copy()
    global_best_score = personal_best_scores[global_best_idx]
    
    # Iterate
    for iteration in range(max_iterations):
        for i in range(n_particles):
            particle = particles[i]
            velocity = velocities[i]
            
            # Update velocity
            for param_name in bounds.keys():
                r1, r2 = random.random(), random.random()
                
                cognitive = c1 * r1 * (personal_best[i][param_name] - particle[param_name])
                social = c2 * r2 * (global_best[param_name] - particle[param_name])
                
                velocity[param_name] = constriction * (
                    w * velocity[param_name] + cognitive + social
                )
            
            # Update position
            for param_name in bounds.keys():
                min_val, max_val = bounds[param_name]
                particle[param_name] += velocity[param_name]
                particle[param_name] = np.clip(particle[param_name], min_val, max_val)
            
            # Evaluate
            score = objective_func(particle)
            
            # Update personal best
            if score < personal_best_scores[i]:
                personal_best[i] = particle.copy()
                personal_best_scores[i] = score
                
                # Update global best
                if score < global_best_score:
                    global_best = particle.copy()
                    global_best_score = score
    
    return global_best, global_best_score


def ant_colony_optimization(
    objective_func: Callable,
    bounds: Dict,
    n_ants: int = 20,
    max_iterations: int = 1000,
    alpha: float = 1.0,  # Pheromone importance
    beta: float = 2.0,  # Heuristic importance
    evaporation: float = 0.1,  # Pheromone evaporation
) -> Tuple[Dict, float]:
    """
    Ant colony optimization for discrete problems.
    
    Args:
        objective_func: Objective function
        bounds: Parameter bounds
        n_ants: Number of ants
        max_iterations: Maximum iterations
        alpha: Pheromone importance
        beta: Heuristic importance
        evaporation: Evaporation rate
        
    Returns:
        (best_params, best_score)
    """
    # Discretize parameter space
    n_values_per_param = 20
    param_values = {}
    
    for param_name, (min_val, max_val) in bounds.items():
        param_values[param_name] = np.linspace(min_val, max_val, n_values_per_param)
    
    # Initialize pheromone matrix
    pheromones = {}
    for param_name in bounds.keys():
        pheromones[param_name] = np.ones(n_values_per_param)
    
    best_params = None
    best_score = float('inf')
    
    for iteration in range(max_iterations):
        # Ants construct solutions
        solutions = []
        scores = []
        
        for ant in range(n_ants):
            solution = {}
            
            for param_name in bounds.keys():
                # Probability distribution
                probs = (pheromones[param_name] ** alpha) * (
                    np.ones(n_values_per_param) ** beta
                )
                probs = probs / (np.sum(probs) + 1e-12)
                
                # Select value
                idx = np.random.choice(n_values_per_param, p=probs)
                solution[param_name] = param_values[param_name][idx]
            
            score = objective_func(solution)
            solutions.append(solution)
            scores.append(score)
            
            # Update best
            if score < best_score:
                best_score = score
                best_params = solution.copy()
        
        # Update pheromones
        for param_name in bounds.keys():
            # Evaporate
            pheromones[param_name] *= (1.0 - evaporation)
            
            # Deposit (best solutions)
            for solution, score in zip(solutions, scores):
                if score < np.percentile(scores, 25):  # Top 25%
                    idx = np.argmin(np.abs(param_values[param_name] - solution[param_name]))
                    pheromones[param_name][idx] += 1.0 / (score + 1e-12)
    
    return best_params or {}, best_score


def genetic_algorithm_advanced(
    objective_func: Callable,
    bounds: Dict,
    population_size: int = 50,
    max_generations: int = 100,
    crossover_rate: float = 0.8,
    mutation_rate: float = 0.1,
    elite_ratio: float = 0.1,
) -> Tuple[Dict, float]:
    """
    Genetic algorithm with advanced crossover.
    
    Args:
        objective_func: Objective function
        bounds: Parameter bounds
        population_size: Population size
        max_generations: Maximum generations
        crossover_rate: Crossover rate
        mutation_rate: Mutation rate
        elite_ratio: Elite ratio
        
    Returns:
        (best_params, best_score)
    """
    # Initialize population
    population = []
    for _ in range(population_size):
        individual = {}
        for param_name, (min_val, max_val) in bounds.items():
            individual[param_name] = random.uniform(min_val, max_val)
        population.append(individual)
    
    # Evaluate initial population
    scores = [objective_func(ind) for ind in population]
    
    for generation in range(max_generations):
        # Sort by fitness
        sorted_indices = np.argsort(scores)
        
        # Elite selection
        elite_count = int(population_size * elite_ratio)
        elite = [population[i] for i in sorted_indices[:elite_count]]
        
        # Create new population
        new_population = elite.copy()
        
        while len(new_population) < population_size:
            # Tournament selection
            tournament_size = 3
            tournament = random.sample(range(population_size), tournament_size)
            parent1_idx = min(tournament, key=lambda i: scores[i])
            parent2_idx = min(
                [i for i in tournament if i != parent1_idx],
                key=lambda i: scores[i]
            )
            
            parent1 = population[parent1_idx]
            parent2 = population[parent2_idx]
            
            # Crossover
            if random.random() < crossover_rate:
                # Blend crossover
                child = {}
                alpha = random.random()
                for param_name in bounds.keys():
                    child[param_name] = (
                        alpha * parent1[param_name] + (1 - alpha) * parent2[param_name]
                    )
                    # Clip to bounds
                    min_val, max_val = bounds[param_name]
                    child[param_name] = np.clip(child[param_name], min_val, max_val)
            else:
                child = parent1.copy()
            
            # Mutation
            for param_name in bounds.keys():
                if random.random() < mutation_rate:
                    min_val, max_val = bounds[param_name]
                    # Gaussian mutation
                    child[param_name] += random.gauss(0, (max_val - min_val) * 0.1)
                    child[param_name] = np.clip(child[param_name], min_val, max_val)
            
            new_population.append(child)
        
        # Update population
        population = new_population
        scores = [objective_func(ind) for ind in population]
    
    # Return best
    best_idx = np.argmin(scores)
    return population[best_idx], scores[best_idx]


def hybrid_optimization(
    objective_func: Callable,
    bounds: Dict,
    method: str = "auto",
) -> Tuple[Dict, float]:
    """
    Hybrid optimization combining multiple methods.
    
    Args:
        objective_func: Objective function
        bounds: Parameter bounds
        method: Optimization method
        
    Returns:
        (best_params, best_score)
    """
    # Try multiple methods and return best
    results = []
    
    # Simulated annealing
    try:
        initial = {name: (b[0] + b[1]) / 2.0 for name, b in bounds.items()}
        result = simulated_annealing(objective_func, initial, bounds, max_iterations=200)
        results.append(result)
    except Exception:
        pass
    
    # Particle swarm
    try:
        result = particle_swarm_optimization(objective_func, bounds, n_particles=20, max_iterations=200)
        results.append(result)
    except Exception:
        pass
    
    # Genetic algorithm
    try:
        result = genetic_algorithm_advanced(objective_func, bounds, population_size=30, max_generations=50)
        results.append(result)
    except Exception:
        pass
    
    # Return best result
    if results:
        best_result = min(results, key=lambda x: x[1])
        return best_result
    
    # Fallback
    return {}, float('inf')

