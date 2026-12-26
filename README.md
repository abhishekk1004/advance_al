# Advanced Algorithms — Beginner to Advanced Study Repository

Bachelor-level study notes with concepts, worked examples, Python implementations, Mermaid diagrams, real-life applications, and practice tasks.

## Learning path
1. Complexity analysis: Big-O, Big-Theta, Big-Omega
2. P, NP, NP-Complete, NP-Hard, reductions
3. Blind (uninformed) and informed search; A*
4. Heuristics: admissibility, greedy search, local search
5. Hill climbing, simulated annealing, GRASP, exhaustive search
6. Knapsack: 0/1, fractional, greedy, dynamic programming
7. Recursive definitions and trees: BST, AVL, Red-Black, B-tree, B+ tree
8. Backtracking, state-space trees, and state capture
9. Multiprocessing, CPU-bound tasks, and process synchronization
10. Practice, benchmarking, and real-world case studies

## Repository map
- `complexity/` Big-O, Big-Omega, Big-Theta, and complexity examples
- `p-np/` P, NP, NP-complete, NP-hard, and polynomial-time reductions
- `search/` BFS, DFS, Greedy Best-First, A*, and heuristic functions
- `search/key-searching.md` linear search, binary search, hashing, and collision resolution
- `algorithm/dijkstra.py` Dijkstra's shortest-path algorithm
- `spanning/` Kruskal's and Prim's minimum spanning-tree algorithms
- `heuristics/` local search, simulated annealing, GRASP, and exhaustive search
- `knapsack/` brute force, fractional greedy, and 0/1 dynamic programming
- `recursion-and-trees/` recursion and BST/AVL/tree comparisons
- `tree/` standalone BST and AVL implementations
- `backtracking/` backtracking, state-space trees, `k^n` vs `n^k`, and state capture
- `multiprocessing/` CPU-bound and I/O-bound tasks, image/data processing, and synchronization
- `Time_Complexity/` introductory greedy and hill-climbing TSP examples
- `visualization/` Mermaid diagrams and animation notes
- `practice/` exercises and evaluation guidance
- `applications/` real-world applications

## Additional example files
- `greedy.py` and `hill_climb.py` at the repository root contain smaller TSP demonstrations.
- `requirements.txt` documents that the core examples require only Python's standard library.

## Running code
Use Python 3.10+ (most examples use only the standard library):
```bash
python path/to/example.py
```
For randomized algorithms, fixed seeds are included for reproducibility.

## How to study each topic
Read the Markdown note, trace the example by hand, run the Python file, change its input, analyze time/space complexity, then attempt the practice questions.

> Important: NP means “nondeterministic polynomial time” and is not synonymous with “not polynomial.” NP-Complete problems are both in NP and NP-hard. NP-hard problems need not be decision problems or belong to NP.
