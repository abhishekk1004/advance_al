from itertools import product

def solve(values, weights, capacity):
    n = len(values)
    best_value, best_items = 0, []
    for bits in product((0, 1), repeat=n):
        weight = sum(weights[i] * bits[i] for i in range(n))
        value = sum(values[i] * bits[i] for i in range(n))
        if weight <= capacity and value > best_value:
            best_value, best_items = value, [i for i, b in enumerate(bits) if b]
    return best_value, best_items

if __name__ == "__main__":
    values = [12, 10, 20, 15, 8, 14, 7, 9]
    weights = [2, 1, 4, 3, 2, 3, 1, 2]
    print(solve(values, weights, capacity=8))
