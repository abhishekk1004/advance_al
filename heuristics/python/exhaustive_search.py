from itertools import product

def exhaustive_binary_objective(n, objective):
    best_bits, best_score = None, float("-inf")
    for bits in product((0, 1), repeat=n):  # 2^n candidates
        score = objective(bits)
        if score > best_score:
            best_bits, best_score = bits, score
    return best_bits, best_score

if __name__ == "__main__":
    # Maximize number of 1s subject to at most two selected positions.
    n = 5
    objective = lambda b: sum(b) if sum(b) <= 2 else -1
    print(exhaustive_binary_objective(n, objective))
