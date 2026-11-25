from heapq import heappush, heappop

def greedy_best_first(graph, start, goal, h):
    heap = [(h[start], start)]
    parent = {start: None}
    visited = set()
    while heap:
        _, node = heappop(heap)
        if node in visited:
            continue
        visited.add(node)
        if node == goal:
            path, cur = [], goal
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return path[::-1]
        for neighbor in graph[node]:
            if neighbor not in parent:
                parent[neighbor] = node
                heappush(heap, (h[neighbor], neighbor))
    return None
