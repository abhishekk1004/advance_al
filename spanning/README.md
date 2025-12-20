# Minimum Spanning Trees

A spanning tree of a connected, undirected graph includes every vertex, is connected, and contains no cycles. It has exactly `V - 1` edges.

A minimum spanning tree (MST) is a spanning tree with the least possible total edge weight.

## Implementations

### Kruskal's algorithm

`kruskal.py` sorts all edges and uses union-find (disjoint sets) to add only edges that join different components.

```bash
python spanning/kruskal.py
```

- Time: `O(E log E)`
- Space: `O(V + E)`
- Representation: edge list

### Prim's algorithm

`prim.py` grows one tree from a starting vertex. It uses a min-heap to select the cheapest edge that reaches an unvisited vertex.

```bash
python spanning/prim.py
```

- Time: `O(E log V)` with a binary heap
- Space: `O(V + E)`
- Representation: adjacency list

## Example graph

Both implementations use a graph with vertices `A` through `F`. The minimum total weight is `10`.

```text
A---4---B
|        |
3        1
|        |
C---1---B
```

The concrete selected edges can vary when ties exist, but the MST total weight cannot.

## Choosing an implementation

- Use Kruskal's algorithm when edges are already stored as a list or the graph is sparse.
- Use Prim's algorithm when the graph is stored as an adjacency list.
- Use either for undirected graphs with non-negative or negative weights, as the cut and cycle properties do not require non-negative weights. The implementations show no spanning tree if the graph is disconnected.

## Why the greedy approach works

Every safe edge chosen by Kruskal or Prim crosses a cut or avoids a cycle under one of the MST cut/cycle properties. Repeating a safe choice produces a global minimum spanning tree.
