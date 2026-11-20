# Recursion — A Complete Starting Point

A function calls itself on a smaller instance. Each call has its own local variables and stack frame.

## Example: factorial
```python
def factorial(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:            # base case
        return 1
    return n * factorial(n - 1)
```
Trace factorial(4):
`4 * factorial(3) → 4 * 3 * factorial(2) → 4 * 3 * 2 * factorial(1) → 4 * 3 * 2 * 1 * factorial(0) → 24`.

Time O(n), stack space O(n). Iterative factorial uses O(1) auxiliary space.

## Recursive structures
A binary tree is either empty or a node with a value and two recursively defined subtrees. This definition is useful because tree algorithms naturally recurse over left and right children.
