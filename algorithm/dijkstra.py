from __future__ import annotations

from heapq import heappop, heappush
from itertools import count
from math import inf
from typing import Hashable, Iterable, List, Mapping, Optional, Tuple, TypeVar, Union

Node = TypeVar("Node", bound=Hashable)
Weight = Union[int, float]


def dijkstra(
    graph: Mapping[Node, Iterable[Tuple[Node, Weight]]],
    start: Node,
    goal: Node,
) -> Tuple[Optional[List[Node]], Weight]:
    distances: dict[Node, Weight | float] = {start: 0}
    previous: dict[Node, Node | None] = {start: None}
    sequence = count()
    queue = [(0, next(sequence), start)]

    while queue:
        distance, _, node = heappop(queue)
        if distance != distances.get(node, inf):
            continue
        if node == goal:
            path = []
            current: Optional[Node] = goal
            while current is not None:
                path.append(current)
                current = previous[current]
            return path[::-1], distance

        for neighbor, weight in graph.get(node, ()):
            if weight < 0:
                raise ValueError("Dijkstra's algorithm requires non-negative edge weights")
            candidate = distance + weight
            if candidate < distances.get(neighbor, inf):
                distances[neighbor] = candidate
                previous[neighbor] = node
                heappush(queue, (candidate, next(sequence), neighbor))

    return None, inf


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [],
    }
    print(dijkstra(graph, "A", "D")) 