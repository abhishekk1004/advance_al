import random

def hill_climb(start, score, neighbors, max_steps=1000):
    current = start
    for _ in range(max_steps):
        candidates = list(neighbors(current))
        if not candidates:
            break
        best = max(candidates, key=score)
        if score(best) <= score(current):
            break
        current = best
    return current, score(current)

if __name__ == "__main__":
    random.seed(7)
    neighbors = lambda x: [x - 1, x + 1] if -10 <= x <= 10 else []
    print(hill_climb(0, lambda x: -(x - 4) ** 2, neighbors))
