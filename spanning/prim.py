"""Find a minimum spanning tree with Prim's algorithm."""

import heapq
from itertools import count


def prim(graph, start):
    """Return the MST edges and total weight for a connected graph.

    Args:
        graph: Adjacency mapping of vertices to (neighbor, weight) pairs.
        start: Vertex from which to grow the spanning tree.
    """
    if start not in graph:
        raise ValueError("Start vertex must be in the graph")

    visited = {start}
    tie_breaker = count()
    candidates = [
        (weight, next(tie_breaker), start, neighbor)
        for neighbor, weight in graph[start]
    ]
    heapq.heapify(candidates)

    mst = []
    total_weight = 0

    while candidates and len(visited) < len(graph):
        weight, _, first, second = heapq.heappop(candidates)
        if second in visited:
            continue

        visited.add(second)
        mst.append((first, second, weight))
        total_weight += weight

        for neighbor, edge_weight in graph[second]:
            if neighbor not in visited:
                heapq.heappush(
                    candidates,
                    (edge_weight, next(tie_breaker), second, neighbor),
                )

    if len(visited) != len(graph):
        raise ValueError("The graph is disconnected; no spanning tree exists")

    return mst, total_weight


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 3)],
        "B": [("A", 4), ("C", 1), ("D", 2)],
        "C": [("A", 3), ("B", 1), ("D", 4), ("E", 2)],
        "D": [("B", 2), ("C", 4), ("E", 3), ("F", 2)],
        "E": [("C", 2), ("D", 3), ("F", 3)],
        "F": [("D", 2), ("E", 3)],
    }

    mst, total_weight = prim(graph, start="A")
    print("Prim minimum spanning tree:")
    for first, second, weight in mst:
        print(f"{first} - {second}: {weight}")
    print(f"Total weight: {total_weight}")
