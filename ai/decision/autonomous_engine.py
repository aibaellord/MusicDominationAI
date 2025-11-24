"""
Autonomous Decision Engine
Multi-criteria optimization: Pareto optimality, game theory, Bayesian decision theory.
Makes optimal decisions across multiple objectives.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from scipy.optimize import minimize


class ParetoOptimizer:
    """
    Pareto optimality for multi-objective optimization.
    """
    
    def __init__(self, objectives: List[callable]):
        self.objectives = objectives
    
    def find_pareto_front(
        self,
        params_list: List[Dict],
        return_indices: bool = False,
    ) -> List[Dict]:
        """
        Finds Pareto-optimal solutions.
        
        Args:
            params_list: List of parameter configurations
            return_indices: If True, return indices instead of params
            
        Returns:
            Pareto-optimal configurations
        """
        if not params_list:
            return []
        
        # Evaluate all objectives for all configurations
        scores = []
        for params in params_list:
            score = [obj(params) for obj in self.objectives]
            scores.append(score)
        
        scores = np.array(scores)
        
        # Find Pareto front
        pareto_indices = []
        n = len(params_list)
        
        for i in range(n):
            is_dominated = False
            for j in range(n):
                if i != j:
                    # Check if j dominates i
                    if np.all(scores[j] <= scores[i]) and np.any(scores[j] < scores[i]):
                        is_dominated = True
                        break
            
            if not is_dominated:
                pareto_indices.append(i)
        
        if return_indices:
            return pareto_indices
        
        return [params_list[i] for i in pareto_indices]
    
    def weighted_sum_optimization(
        self,
        initial_params: Dict,
        bounds: Dict,
        weights: Optional[List[float]] = None,
    ) -> Tuple[Dict, List[float]]:
        """
        Weighted sum of objectives.
        
        Args:
            initial_params: Initial parameters
            bounds: Parameter bounds
            weights: Objective weights (default: equal)
            
        Returns:
            (optimal_params, objective_values)
        """
        if weights is None:
            weights = [1.0 / len(self.objectives)] * len(self.objectives)
        
        def combined_objective(params_dict):
            # Convert dict to array for scipy
            param_array = np.array([params_dict[k] for k in sorted(bounds.keys())])
            
            # Evaluate objectives
            obj_values = [obj(params_dict) for obj in self.objectives]
            
            # Weighted sum
            return sum(w * v for w, v in zip(weights, obj_values))
        
        # Convert initial to array
        x0 = np.array([initial_params[k] for k in sorted(bounds.keys())])
        
        # Bounds for scipy
        scipy_bounds = [bounds[k] for k in sorted(bounds.keys())]
        
        # Optimize
        result = minimize(
            combined_objective,
            x0,
            method='L-BFGS-B',
            bounds=scipy_bounds,
        )
        
        # Convert back to dict
        optimal_params = {
            k: result.x[i] for i, k in enumerate(sorted(bounds.keys()))
        }
        
        # Evaluate objectives
        obj_values = [obj(optimal_params) for obj in self.objectives]
        
        return optimal_params, obj_values


class GameTheorySolver:
    """
    Game theory for multi-agent decision making.
    """
    
    def __init__(self, agents: List[str], strategies: Dict[str, List[Dict]]):
        self.agents = agents
        self.strategies = strategies
    
    def nash_equilibrium(
        self,
        payoff_matrix: np.ndarray,
    ) -> Tuple[List[int], float]:
        """
        Finds Nash equilibrium.
        
        Args:
            payoff_matrix: [agent1_strategies, agent2_strategies, ...]
            
        Returns:
            (strategy_indices, payoff)
        """
        # Simplified: find best response
        n_agents = len(self.agents)
        n_strategies = [len(self.strategies[agent]) for agent in self.agents]
        
        # Brute force for small games
        best_payoff = -np.inf
        best_strategies = None
        
        for i in range(n_strategies[0]):
            for j in range(n_strategies[1] if n_agents > 1 else 1):
                if n_agents == 2:
                    payoff = payoff_matrix[i, j]
                else:
                    payoff = payoff_matrix[i]  # Single agent
                
                if payoff > best_payoff:
                    best_payoff = payoff
                    best_strategies = [i, j] if n_agents > 1 else [i]
        
        return best_strategies, best_payoff
    
    def cooperative_game(
        self,
        coalition_values: Dict[Tuple, float],
    ) -> Dict[str, float]:
        """
        Shapley value for cooperative games.
        
        Args:
            coalition_values: Value of each coalition
            
        Returns:
            Shapley value per agent
        """
        n_agents = len(self.agents)
        shapley_values = {agent: 0.0 for agent in self.agents}
        
        # Compute Shapley value
        for agent in self.agents:
            for coalition in self._all_coalitions(n_agents):
                if agent not in coalition:
                    coalition_with = tuple(sorted(coalition + (agent,)))
                    coalition_without = tuple(sorted(coalition))
                    
                    marginal = (
                        coalition_values.get(coalition_with, 0.0) -
                        coalition_values.get(coalition_without, 0.0)
                    )
                    
                    # Weight: |S|!(n-|S|-1)!/n!
                    s = len(coalition)
                    weight = (
                        np.math.factorial(s) *
                        np.math.factorial(n_agents - s - 1) /
                        np.math.factorial(n_agents)
                    )
                    
                    shapley_values[agent] += weight * marginal
        
        return shapley_values
    
    def _all_coalitions(self, n: int) -> List[Tuple]:
        """Generate all possible coalitions."""
        from itertools import combinations
        
        coalitions = []
        for r in range(n):
            for combo in combinations(range(n), r):
                coalitions.append(combo)
        return coalitions


class BayesianDecisionMaker:
    """
    Bayesian decision theory for optimal decisions under uncertainty.
    """
    
    def __init__(self, prior: Optional[Dict] = None):
        self.prior = prior or {}
        self.posterior = {}
    
    def update_belief(
        self,
        evidence: Dict,
        likelihood: callable,
    ) -> Dict:
        """
        Updates beliefs using Bayes' theorem.
        
        Args:
            evidence: Observed evidence
            likelihood: Likelihood function P(evidence|hypothesis)
            
        Returns:
            Updated posterior
        """
        # Initialize prior if needed
        if not self.prior:
            self.prior = {h: 1.0 for h in self._get_hypotheses()}
            total = sum(self.prior.values())
            self.prior = {h: p / total for h, p in self.prior.items()}
        
        # Compute posterior
        posterior = {}
        total = 0.0
        
        for hypothesis in self.prior:
            prior_prob = self.prior[hypothesis]
            likelihood_prob = likelihood(evidence, hypothesis)
            
            posterior[hypothesis] = prior_prob * likelihood_prob
            total += posterior[hypothesis]
        
        # Normalize
        self.posterior = {h: p / total for h, p in posterior.items()}
        
        return self.posterior
    
    def optimal_action(
        self,
        actions: List[Dict],
        utility: callable,
    ) -> Tuple[Dict, float]:
        """
        Chooses optimal action using expected utility.
        
        Args:
            actions: List of possible actions
            utility: Utility function U(action, outcome)
            
        Returns:
            (optimal_action, expected_utility)
        """
        if not self.posterior:
            self.posterior = self.prior
        
        best_action = None
        best_utility = -np.inf
        
        for action in actions:
            # Expected utility
            expected = 0.0
            for hypothesis, prob in self.posterior.items():
                outcome_utility = utility(action, hypothesis)
                expected += prob * outcome_utility
            
            if expected > best_utility:
                best_utility = expected
                best_action = action
        
        return best_action, best_utility
    
    def _get_hypotheses(self) -> List[str]:
        """Get list of hypotheses (placeholder)."""
        return ["hypothesis_1", "hypothesis_2", "hypothesis_3"]


class AutonomousDecisionEngine:
    """
    Main autonomous decision engine combining all methods.
    """
    
    def __init__(
        self,
        objectives: List[callable],
        constraints: Optional[List[callable]] = None,
    ):
        self.objectives = objectives
        self.constraints = constraints or []
        self.pareto_optimizer = ParetoOptimizer(objectives)
        self.bayesian_decision = BayesianDecisionMaker()
    
    def make_decision(
        self,
        params_candidates: List[Dict],
        method: str = "pareto",
        weights: Optional[List[float]] = None,
    ) -> Dict:
        """
        Makes optimal decision from candidates.
        
        Args:
            params_candidates: Candidate parameter configurations
            method: "pareto", "weighted", or "bayesian"
            weights: Objective weights (for weighted method)
            
        Returns:
            Optimal configuration
        """
        if method == "pareto":
            # Find Pareto front
            pareto_front = self.pareto_optimizer.find_pareto_front(params_candidates)
            
            if pareto_front:
                # Choose first Pareto-optimal solution
                return pareto_front[0]
            else:
                return params_candidates[0] if params_candidates else {}
        
        elif method == "weighted":
            # Weighted sum optimization
            if not params_candidates:
                return {}
            
            initial = params_candidates[0]
            bounds = self._infer_bounds(params_candidates)
            
            optimal, _ = self.pareto_optimizer.weighted_sum_optimization(
                initial, bounds, weights
            )
            return optimal
        
        elif method == "bayesian":
            # Bayesian decision making
            if not params_candidates:
                return {}
            
            # Evaluate candidates
            scores = []
            for params in params_candidates:
                score = [obj(params) for obj in self.objectives]
                scores.append(score)
            
            # Use expected utility
            actions = [{"params": p, "index": i} for i, p in enumerate(params_candidates)]
            
            def utility(action, outcome):
                idx = action["index"]
                # Multi-objective utility (weighted sum)
                if weights:
                    return sum(w * s for w, s in zip(weights, scores[idx]))
                else:
                    return -np.mean(scores[idx])  # Minimize (negative of mean)
            
            optimal_action, _ = self.bayesian_decision.optimal_action(actions, utility)
            return optimal_action["params"]
        
        else:
            return params_candidates[0] if params_candidates else {}
    
    def _infer_bounds(self, params_list: List[Dict]) -> Dict:
        """Infers parameter bounds from candidates."""
        if not params_list:
            return {}
        
        bounds = {}
        for key in params_list[0].keys():
            values = [p[key] for p in params_list if key in p]
            if values:
                min_val = min(values)
                max_val = max(values)
                # Expand by 10%
                range_val = max_val - min_val
                bounds[key] = (
                    min_val - 0.1 * range_val,
                    max_val + 0.1 * range_val,
                )
        
        return bounds

