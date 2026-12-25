# Search Algorithms

A search problem has a state space, initial state, actions, transition model, and goal test.

## Blind / uninformed search
The algorithm does not use a heuristic estimate of distance to the goal.
- **BFS** explores by increasing depth. Complete; optimal when all edge costs are equal. Time/space O(V+E).
- **DFS** explores deeply before backtracking. Time O(V+E); memory often O(V) for graph implementation, or O(depth) for tree search. Not generally optimal or complete on infinite spaces.

“Blind” does not mean the algorithm performs no calculations; it means it has no domain-specific estimate guiding the search.

## Informed search
Uses heuristic h(n), an estimate of remaining cost.
- **Greedy Best-First** prioritizes lowest h(n). Often fast, but not generally optimal.
- **A\*** prioritizes f(n)=g(n)+h(n), where g is cost so far and h estimates cost remaining.

## A* properties
For graph-search A*, a consistent heuristic (h(n) ≤ c(n,n') + h(n')) supports optimality with closed-set handling. An admissible heuristic never overestimates true optimal remaining cost h*(n): h(n) ≤ h*(n). Admissibility alone is sufficient for tree-search A*; graph-search details matter if heuristic is inconsistent.

```mermaid
flowchart LR
  Start -->|"uninformed"| BFS
  Start --> DFS
  Start2["Search"] -->|"uses estimate h(n)"| Greedy
  Start2 --> AStar["A*: f=g+h"]
```

## Searching for keys in data structures

For finding a key in a stored collection, use:

- **Linear search:** works on unsorted arrays and linked lists in `O(n)`.
- **Binary search:** requires sorted random-access data and uses `O(log n)`.
- **Hashing:** averages `O(1)` lookup with a hash table, but can degrade to `O(n)` under collisions or a poor hash function.

See [key-searching.md](key-searching.md) for the definitions, iterative and recursive binary-search implementations, hash functions, open addressing, separate chaining, and collision analysis.
