# Spanning Trees: Kruskal's and Prim's Algorithms

A **spanning tree** of a connected, undirected graph is a subgraph that:

- includes every vertex;
- remains connected; and
- has no cycles.

A spanning tree with `V` vertices always has exactly `V - 1` edges. A graph may have many different spanning trees.

A **minimum spanning tree (MST)** is a spanning tree whose total edge weight is as small as possible. MSTs are useful for designing low-cost networks, such as connecting buildings with cables or cities with roads.

These algorithms assume the input is a connected, undirected graph with edge weights. If the graph is disconnected, no spanning tree exists.

## Kruskal's algorithm

Kruskal's algorithm considers edges in increasing order of weight. It adds an edge when that edge connects two components that are not already connected; this avoids creating a cycle. A disjoint-set (union-find) data structure efficiently tracks the components.

1. Sort all edges by weight.
2. Start with each vertex in its own component.
3. For each edge in sorted order, add it if its endpoints are in different components, then merge those components.
4. Stop after selecting `V - 1` edges.

**Time complexity:** `O(E log E)`, dominated by sorting the `E` edges.  
**Space complexity:** `O(V + E)` for the edge list and disjoint-set structure.

Run the example with:

```bash
python kruskal.py
```

## Prim's algorithm

Prim's algorithm grows a single tree. Starting from one vertex, it repeatedly chooses the minimum-weight edge that connects a vertex in the tree to a vertex outside it. A min-heap helps find the next edge efficiently.

1. Start from any vertex.
2. Add its outgoing edges to a min-heap.
3. Repeatedly select the cheapest edge leading to an unvisited vertex, add that vertex and edge, and add its outgoing edges to the heap.
4. Stop after visiting all vertices.

**Time complexity:** `O(E log V)` with an adjacency list and a binary heap.  
**Space complexity:** `O(V + E)` for the adjacency list, heap, and visited set.

Run the example with:

```bash
python prim.py
```

## Example graph

Both programs use the same undirected graph:

| Edge | Weight |
|---|---:|
| A-B | 4 |
| A-C | 3 |
| B-C | 1 |
| B-D | 2 |
| C-D | 4 |
| C-E | 2 |
| D-E | 3 |
| D-F | 2 |
| E-F | 3 |

The minimum total weight is `10`. The exact MST edges may differ when multiple equally good choices exist, but the total weight will still be minimum.

## Choosing an algorithm

- **Kruskal** is often a natural choice when the graph is given as an edge list, or when it is sparse.
- **Prim** is often convenient when the graph is represented by adjacency lists and you want to grow the tree from a chosen start vertex.

Both are greedy algorithms: each makes a locally cheapest valid choice, and for MSTs these choices lead to a globally minimum spanning tree.
