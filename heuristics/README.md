# Heuristic and Approximate Algorithms

Heuristics aim for useful solutions when exact optimization is expensive. A heuristic may lack a proof of optimality; empirical evaluation should compare it with a baseline.

## Greedy
At each step, choose the locally attractive option. It is efficient but local choices can prevent the global optimum. Greedy is optimal only for problems/structures with a proven property (e.g. fractional knapsack).

## Local search / hill climbing
Start with a candidate, inspect neighboring candidates, and move to an improvement. It may stop at a local optimum, plateau, or ridge.

## Simulated annealing
Sometimes accepts worse moves to escape local optima. For a minimization objective, accept improvement; otherwise accept with probability exp(-Δ/T), where Δ is positive worsening and T is temperature. Temperature cools over time.

## GRASP
Greedy Randomized Adaptive Search Procedure:
1. Construction: build a candidate using a restricted candidate list (RCL) balancing greedy and randomized choices.
2. Local search: improve the candidate.
3. Repeat for multiple iterations; retain best solution.

## Exhaustive search
Enumerates all candidates and returns the best feasible. Often exponential, but provides an exact baseline on small instances.
