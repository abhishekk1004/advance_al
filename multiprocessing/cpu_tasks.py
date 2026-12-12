"""CPU-bound multiprocessing example."""

from multiprocessing import Pool


def crunch_number(value):
    total = 0
    for number in range(1, 10001):
        total += (number * value) % 1009
    return total


if __name__ == "__main__":
    with Pool() as pool:
        results = pool.map(crunch_number, range(1, 9))
    print("Results:", results)
