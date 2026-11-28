from time import perf_counter

def constant_time(items):
    return items[0] if items else None  # O(1)

def linear_time(items, target):
    for x in items:                     # O(n)
        if x == target:
            return True
    return False

def quadratic_pairs(items):
    count = 0
    for i in range(len(items)):         # O(n)
        for j in range(i + 1, len(items)):  # O(n) total inner work
            count += 1
    return count                         # O(n^2)

if __name__ == "__main__":
    data = list(range(10_000))
    start = perf_counter()
    linear_time(data, -1)
    print(f"Linear scan: {perf_counter() - start:.6f}s")
