# Dijkstra's Shortest-Path Algorithm

Dijkstra's algorithm finds the shortest paths from a starting vertex to vertices in a weighted graph. It works only with non-negative edge weights.

## Core idea

Maintain the smallest known distance to every visited or discovered vertex. Repeatedly select the undiscovered vertex with the smallest known distance, then relax each of its outgoing edges:

```text
candidate = current_distance + edge_weight
if candidate < known_distance[neighbor]:
    known_distance[neighbor] = candidate
    previous[neighbor] = current
```

Once a vertex is removed from the priority queue with the smallest known distance, that distance is final for Dijkstra's algorithm.

## Example

The implementation in `dijkstra.py` uses this graph:

```text
A --4--> B --1--> D
 \        ^       ^
  1       2       5
  \--> C --------/
```

The shortest path from `A` to `D` is `A -> C -> B -> D`, with total cost `4`.

## Running the example

```bash
python algorithm/dijkstra.py
```

Example result:

```text
(['A', 'C', 'B', 'D'], 4)
```

The function returns `(path, distance)`. If no path exists, it returns `(None, inf)`.

## Complexity

With a binary heap and adjacency-list representation:

- Time: `O((V + E) log V)`
- Space: `O(V)`

An efficient implementation uses a priority queue. Negative edge weights are rejected because Dijkstra's non-negative-weight invariant would be invalid.

## Limitations

- Dijkstra's algorithm does not handle negative edge weights; use the Bellman-Ford algorithm for graphs that may contain them.
- For a known destination, a priority queue can stop as soon as the destination is removed.
- Informed search such as A* can outperform Dijkstra on one destination when a consistent admissible heuristic is available.
