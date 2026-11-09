import random

def grasp(items, value, cost, capacity, iterations=100, rcl_size=3, seed=7):
    random.seed(seed)
    best, best_value = [], 0
    for _ in range(iterations):
        remaining = list(items)
        chosen, total_cost, total_value = [], 0, 0
        while remaining:
            feasible = [i for i in remaining if total_cost + cost[i] <= capacity]
            if not feasible:
                break
            # Sort candidates by value/cost descending; randomize among top RCL.
            ranked = sorted(feasible, key=lambda i: value[i] / cost[i], reverse=True)
            candidate = random.choice(ranked[:rcl_size])
            chosen.append(candidate)
            total_cost += cost[candidate]
            total_value += value[candidate]
            remaining.remove(candidate)
        if total_value > best_value:
            best, best_value = chosen, total_value
    return best, best_value

if __name__ == "__main__":
    items = ["map", "water", "food", "camera"]
    values = {"map": 8, "water": 10, "food": 9, "camera": 12}
    costs = {"map": 2, "water": 3, "food": 2, "camera": 4}
    print(grasp(items, values, costs, capacity=6))
