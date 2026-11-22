from heapq import heappush, heappop

def a_star(graph, start, goal, h):
    # graph[node] = [(neighbor, edge_cost), ...]
    open_heap = [(h[start], 0, start)]
    came_from = {start: None}
    g_score = {start: 0}
    while open_heap:
        f, g, node = heappop(open_heap)
        if g != g_score.get(node, float("inf")):
            continue  # stale heap entry
        if node == goal:
            path, cur = [], goal
            while cur is not None:
                path.append(cur)
                cur = came_from[cur]
            return path[::-1], g
        for neighbor, cost in graph[node]:
            tentative = g + cost
            if tentative < g_score.get(neighbor, float("inf")):
                g_score[neighbor] = tentative
                came_from[neighbor] = node
                heappush(open_heap, (tentative + h[neighbor], tentative, neighbor))
    return None, float("inf")

if __name__ == "__main__":
    graph = {
        "S": [("A", 1), ("B", 4)], "A": [("G", 5)],
        "B": [("G", 1)], "G": []
    }
    heuristic = {"S": 2, "A": 1, "B": 1, "G": 0}
    print(a_star(graph, "S", "G", heuristic))
