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
8. Practice, benchmarking, and real-world case studies

## Repository map
- `01-complexity/` complexity analysis and Python demonstrations
- `02-p-np/` computational complexity classes and reductions
- `03-search/` BFS, DFS, Greedy Best-First, A*
- `04-heuristics/` local search, simulated annealing, GRASP, exhaustive search
- `05-knapsack/` brute force, fractional greedy, 0/1 dynamic programming
- `06-recursion-and-trees/` recursion, BST, AVL, Red-Black, B-tree, B+ tree
- `07-visualization/` Mermaid diagrams and animation ideas
- `08-practice/` exercises and answer guidance
- `09-applications/` practical scenarios

## Running code
Use Python 3.10+ (most examples use only the standard library):
```bash
python path/to/example.py
```
For randomized algorithms, fixed seeds are included for reproducibility.

## How to study each topic
Read the Markdown note, trace the example by hand, run the Python file, change its input, analyze time/space complexity, then attempt the practice questions.

> Important: NP means “nondeterministic polynomial time” and is not synonymous with “not polynomial.” NP-Complete problems are both in NP and NP-hard. NP-hard problems need not be decision problems or belong to NP.
