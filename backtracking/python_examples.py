"""Small backtracking and state-capture examples."""


def generate_strings(alphabet, length):
    """Generate every string of the requested length."""
    result = []
    path = []

    def search():
        if len(path) == length:
            result.append("".join(path))
            return

        for symbol in alphabet:
            path.append(symbol)
            search()
            path.pop()

    search()
    return result


def permutations(values):
    """Generate permutations without mutating the input list."""
    result = []
    path = []
    used = [False] * len(values)

    def search():
        if len(path) == len(values):
            result.append(path.copy())
            return

        for index, value in enumerate(values):
            if used[index]:
                continue
            used[index] = True
            path.append(value)
            search()
            path.pop()
            used[index] = False

    search()
    return result


if __name__ == "__main__":
    strings = generate_strings(["a", "b"], 3)
    print("Binary strings:", strings)
    print("Count:", len(strings))

    print("Permutations:", permutations([1, 2, 3]))
