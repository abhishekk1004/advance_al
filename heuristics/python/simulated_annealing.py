import math
import random

def simulated_annealing(initial, energy, neighbor, iterations=500, temp=10.0, cooling=0.99, seed=7):
    random.seed(seed)
    current = best = initial
    current_energy = best_energy = energy(current)
    T = temp
    for _ in range(iterations):
        candidate = neighbor(current)
        candidate_energy = energy(candidate)
        delta = candidate_energy - current_energy  # minimization
        if delta < 0 or random.random() < math.exp(-delta / max(T, 1e-12)):
            current, current_energy = candidate, candidate_energy
        if current_energy < best_energy:
            best, best_energy = current, current_energy
        T *= cooling
    return best, best_energy

if __name__ == "__main__":
    neighbor = lambda x: x + random.choice([-1, 1])
    print(simulated_annealing(10, lambda x: (x - 2) ** 2, neighbor))
