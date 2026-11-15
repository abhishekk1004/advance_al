def fractional_knapsack(values, weights, capacity):
    items = sorted(range(len(values)), key=lambda i: values[i] / weights[i], reverse=True)
    total_value, chosen = 0.0, []
    remaining = capacity
    for i in items:
        if remaining <= 0:
            break
        take = min(1.0, remaining / weights[i])
        total_value += take * values[i]
        remaining -= take * weights[i]
        chosen.append((i, take))
    return total_value, chosen

if __name__ == "__main__":
    print(fractional_knapsack([60, 100, 120], [10, 20, 30], 50))
