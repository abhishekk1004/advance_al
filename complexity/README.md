# Computational Complexity

Complexity studies how resource use (usually time or memory) grows with input size n.

## Asymptotic notation
- **O(f(n))**: asymptotic upper bound; often used for worst-case growth.
- **Ω(f(n))**: asymptotic lower bound.
- **Θ(f(n))**: tight bound, both O and Ω.
These describe growth, not exact seconds. Constants and machine differences are ignored asymptotically.

## Common growth
| Class | Example | Growth |
|---|---|---|
| O(1) | array index access | constant |
| O(log n) | binary search | logarithmic |
| O(n) | scan a list | linear |
| O(n log n) | merge sort | linearithmic |
| O(n²) | compare every pair | quadratic |
| O(2ⁿ) | enumerate subsets | exponential |
| O(n!) | enumerate permutations | factorial |

```mermaid
xychart-beta
  x-axis "Input size n" [1, 2, 3, 4, 5]
  y-axis "Relative operations" 0 --> 30
  line [1, 2, 3, 4, 5]
  line [1, 4, 9, 16, 25]
```
