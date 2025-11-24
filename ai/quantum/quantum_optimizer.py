"""
Quantum-Inspired Optimization - Next-Level
Quantum-inspired algorithms for faster convergence and better global optimization.
"""

from __future__ import annotations

from typing import List, Dict, Any, Optional, Tuple
import numpy as np
import random
import math


class QuantumParticle:
    """Quantum particle for optimization"""
    
    def __init__(self, dim: int, bounds: List[Tuple[float, float]]):
        self.dim = dim
        self.bounds = bounds
        
        # Position (current solution)
        self.position = np.array([
            random.uniform(bounds[i][0], bounds[i][1]) for i in range(dim)
        ], dtype=np.float32)
        
        # Velocity
        self.velocity = np.random.uniform(-1.0, 1.0, dim).astype(np.float32)
        
        # Best position found by this particle
        self.best_position = self.position.copy()
        self.best_fitness = float('-inf')
        
        # Quantum state
        self.quantum_state = np.random.uniform(0.0, 1.0, dim).astype(np.float32)
    
    def update_quantum_state(self, alpha: float = 0.5):
        """Update quantum state using quantum mechanics principles"""
        # Quantum superposition
        self.quantum_state = alpha * self.quantum_state + (1 - alpha) * np.random.uniform(0.0, 1.0, self.dim)
        
        # Quantum tunneling (allow escaping local minima)
        if random.random() < 0.1:  # 10% chance
            tunnel_idx = random.randint(0, self.dim - 1)
            self.position[tunnel_idx] = random.uniform(
                self.bounds[tunnel_idx][0],
                self.bounds[tunnel_idx][1]
            )
    
    def update_position(self, w: float = 0.7, c1: float = 1.5, c2: float = 1.5, gbest_position: np.ndarray = None):
        """Update position using PSO with quantum mechanics"""
        if gbest_position is None:
            gbest_position = self.best_position
        
        # Quantum-inspired velocity update
        r1 = np.random.random(self.dim)
        r2 = np.random.random(self.dim)
        
        # Quantum interference term
        quantum_term = self.quantum_state * np.sin(2 * np.pi * self.quantum_state)
        
        # Velocity update
        self.velocity = (
            w * self.velocity +
            c1 * r1 * (self.best_position - self.position) +
            c2 * r2 * (gbest_position - self.position) +
            0.1 * quantum_term
        )
        
        # Update position
        self.position += self.velocity
        
        # Apply bounds
        for i in range(self.dim):
            self.position[i] = np.clip(
                self.position[i],
                self.bounds[i][0],
                self.bounds[i][1]
            )
    
    def evaluate(self, fitness_func) -> float:
        """Evaluate fitness"""
        fitness = fitness_func(self.position)
        if fitness > self.best_fitness:
            self.best_fitness = fitness
            self.best_position = self.position.copy()
        return fitness


class QuantumAnnealing:
    """Simulated quantum annealing for optimization"""
    
    def __init__(
        self,
        initial_temp: float = 100.0,
        final_temp: float = 0.1,
        cooling_rate: float = 0.95,
    ):
        self.initial_temp = initial_temp
        self.final_temp = final_temp
        self.cooling_rate = cooling_rate
        self.current_temp = initial_temp
    
    def anneal(
        self,
        fitness_func,
        initial_solution: np.ndarray,
        bounds: List[Tuple[float, float]],
        max_iterations: int = 1000,
    ) -> Tuple[np.ndarray, float]:
        """
        Perform quantum annealing.
        
        Args:
            fitness_func: Fitness function
            initial_solution: Initial solution
            bounds: Parameter bounds
            max_iterations: Maximum iterations
            
        Returns:
            (best_solution, best_fitness)
        """
        current_solution = initial_solution.copy()
        current_fitness = fitness_func(current_solution)
        best_solution = current_solution.copy()
        best_fitness = current_fitness
        
        self.current_temp = self.initial_temp
        
        for iteration in range(max_iterations):
            # Generate neighbor using quantum fluctuations
            neighbor = self._quantum_fluctuation(current_solution, bounds)
            
            # Evaluate neighbor
            neighbor_fitness = fitness_func(neighbor)
            
            # Accept or reject
            delta = neighbor_fitness - current_fitness
            
            if delta > 0 or random.random() < math.exp(delta / (self.current_temp + 1e-10)):
                current_solution = neighbor
                current_fitness = neighbor_fitness
                
                if current_fitness > best_fitness:
                    best_solution = current_solution.copy()
                    best_fitness = current_fitness
            
            # Cool down
            self.current_temp *= self.cooling_rate
            
            if self.current_temp < self.final_temp:
                break
        
        return best_solution, best_fitness
    
    def _quantum_fluctuation(
        self,
        solution: np.ndarray,
        bounds: List[Tuple[float, float]],
    ) -> np.ndarray:
        """Generate neighbor using quantum fluctuations"""
        neighbor = solution.copy()
        
        # Quantum tunneling probability
        tunnel_prob = math.exp(-self.current_temp / self.initial_temp)
        
        for i in range(len(solution)):
            if random.random() < tunnel_prob:
                # Quantum tunneling: jump to random position
                neighbor[i] = random.uniform(bounds[i][0], bounds[i][1])
            else:
                # Small quantum fluctuation
                fluctuation = random.gauss(0, 0.1 * (bounds[i][1] - bounds[i][0]))
                neighbor[i] = np.clip(
                    neighbor[i] + fluctuation,
                    bounds[i][0],
                    bounds[i][1]
                )
        
        return neighbor


class QuantumPSO:
    """Quantum Particle Swarm Optimization"""
    
    def __init__(
        self,
        num_particles: int = 30,
        max_iterations: int = 100,
        w: float = 0.7,
        c1: float = 1.5,
        c2: float = 1.5,
    ):
        self.num_particles = num_particles
        self.max_iterations = max_iterations
        self.w = w
        self.c1 = c1
        self.c2 = c2
    
    def optimize(
        self,
        fitness_func,
        bounds: List[Tuple[float, float]],
    ) -> Tuple[np.ndarray, float]:
        """
        Optimize using Quantum PSO.
        
        Args:
            fitness_func: Fitness function
            bounds: Parameter bounds
            
        Returns:
            (best_solution, best_fitness)
        """
        dim = len(bounds)
        
        # Initialize particles
        particles = [QuantumParticle(dim, bounds) for _ in range(self.num_particles)]
        
        # Global best
        gbest_position = particles[0].best_position.copy()
        gbest_fitness = particles[0].best_fitness
        
        # Evaluate initial population
        for particle in particles:
            fitness = particle.evaluate(fitness_func)
            if fitness > gbest_fitness:
                gbest_fitness = fitness
                gbest_position = particle.best_position.copy()
        
        # Main loop
        for iteration in range(self.max_iterations):
            # Update particles
            for particle in particles:
                # Update quantum state
                particle.update_quantum_state(alpha=0.5)
                
                # Update position
                particle.update_position(self.w, self.c1, self.c2, gbest_position)
                
                # Evaluate
                fitness = particle.evaluate(fitness_func)
                
                # Update global best
                if fitness > gbest_fitness:
                    gbest_fitness = fitness
                    gbest_position = particle.best_position.copy()
        
        return gbest_position, gbest_fitness


class QuantumOptimizer:
    """High-level quantum-inspired optimizer"""
    
    def __init__(
        self,
        method: str = "quantum_pso",
        num_particles: int = 30,
        max_iterations: int = 100,
    ):
        self.method = method
        self.num_particles = num_particles
        self.max_iterations = max_iterations
        
        if method == "quantum_pso":
            self.optimizer = QuantumPSO(num_particles, max_iterations)
        elif method == "quantum_annealing":
            self.optimizer = QuantumAnnealing()
        else:
            self.optimizer = QuantumPSO(num_particles, max_iterations)
    
    def optimize_config(
        self,
        fitness_func,
        param_bounds: Dict[str, Tuple[float, float]],
    ) -> Dict[str, float]:
        """
        Optimize configuration using quantum-inspired methods.
        
        Args:
            fitness_func: Function that takes config dict and returns fitness
            param_bounds: Dict of {param_name: (min, max)}
            
        Returns:
            Optimal configuration
        """
        # Convert bounds to list
        param_names = list(param_bounds.keys())
        bounds = [param_bounds[name] for name in param_names]
        
        # Wrapper fitness function
        def wrapped_fitness(solution: np.ndarray) -> float:
            config = {name: float(solution[i]) for i, name in enumerate(param_names)}
            return fitness_func(config)
        
        # Optimize
        if self.method == "quantum_annealing":
            # Initial solution
            initial = np.array([
                random.uniform(bounds[i][0], bounds[i][1]) for i in range(len(bounds))
            ])
            best_solution, best_fitness = self.optimizer.anneal(
                wrapped_fitness, initial, bounds, self.max_iterations
            )
        else:
            best_solution, best_fitness = self.optimizer.optimize(wrapped_fitness, bounds)
        
        # Convert back to config dict
        optimal_config = {name: float(best_solution[i]) for i, name in enumerate(param_names)}
        
        return optimal_config

