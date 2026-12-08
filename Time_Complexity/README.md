# Travelling Salesman Problem Examples

The Travelling Salesman Problem (TSP) asks for the shortest tour that visits every city once and returns to the starting city. This folder contains two introductory approximate solutions for a fixed set of five two-dimensional cities.

## Files

- `greedy.py`: constructs a tour by always visiting the nearest unvisited city.
- `hill_climb.py`: starts with a random tour and swaps pairs of cities until no improving swap remains.

## Running the examples

```bash
python Time_Complexity/greedy.py
python Time_Complexity/hill_climb.py
```

The same examples also appear at the repository root as `greedy.py` and `hill_climb.py`. The root copies are useful for quick experiments, but the folder versions are the organized topic examples.

## Greedy nearest-neighbor algorithm

1. Start at the selected city.
2. Mark it visited.
3. Choose the closest unvisited city.
4. Repeat until every city appears in the tour.
5. Return to the starting city.

For `n` cities, the implementation compares remaining cities in nested loops and is `O(n²)` in time, with `O(n)` memory for the tour and visited list.

The nearest-neighbor rule is fast but not guaranteed to produce the shortest tour.

## Hill climbing

Hill climbing represents a tour as a permutation of city indexes. It evaluates pair swaps, keeps an improving swap, and stops at a local optimum when no tested neighbor is better.

The implementation is randomized because it shuffles the initial tour. The root and folder versions do not seed the random generator, so repeated runs can produce different starting tours and output.

## Complexity and limitations

The exact TSP problem has:

- Exponential exhaustive-search complexity when every permutation is tested.
- `Theta(n!)` candidate tours if no additional pruning or problem structure is used.

Greedy nearest-neighbor and hill climbing are faster approximate methods, but neither proves global optimality. Use brute-force or dynamic programming for exact small instances, and heuristics or mixed-integer optimization for larger instances.

## Experiment ideas

- Add several initial starting cities to the greedy algorithm.
- Seed the hill-climbing random shuffle for reproducible runs.
- Count neighbor evaluations and compare the returned tour lengths.
- Add the closing distance from the last city to the start; both implementations do this conceptually in the hill-climbing objective.
