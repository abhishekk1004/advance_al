"""Find a minimum spanning tree with Kruskal's algorithm."""


def kruskal(vertices, edges):
    """Return the MST edges and total weight for a connected graph.

    Args:
        vertices: Iterable of vertex labels.
        edges: Iterable of (weight, vertex_a, vertex_b) tuples.
    """
    parent = {vertex: vertex for vertex in vertices}
    size = {vertex: 1 for vertex in parent}

    def find(vertex):
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    def union(first, second):
        root_first = find(first)
        root_second = find(second)
        if root_first == root_second:
            return False

        if size[root_first] < size[root_second]:
            root_first, root_second = root_second, root_first
        parent[root_second] = root_first
        size[root_first] += size[root_second]
        return True

    mst = []
    total_weight = 0

    for weight, first, second in sorted(edges):
        if first not in parent or second not in parent:
            raise ValueError("Every edge endpoint must be in vertices")
        if union(first, second):
            mst.append((first, second, weight))
            total_weight += weight
            if len(mst) == len(parent) - 1:
                break

    if len(mst) != len(parent) - 1:
        raise ValueError("The graph is disconnected; no spanning tree exists")

    return mst, total_weight


if __name__ == "__main__":
    vertices = ["A", "B", "C", "D", "E", "F"]
    edges = [
        (4, "A", "B"),
        (3, "A", "C"),
        (1, "B", "C"),
        (2, "B", "D"),
        (4, "C", "D"),
        (2, "C", "E"),
        (3, "D", "E"),
        (2, "D", "F"),
        (3, "E", "F"),
    ]

    mst, total_weight = kruskal(vertices, edges)
    print("Kruskal minimum spanning tree:")
    for first, second, weight in mst:
        print(f"{first} - {second}: {weight}")
    print(f"Total weight: {total_weight}")
