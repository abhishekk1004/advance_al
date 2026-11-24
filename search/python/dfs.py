def dfs(graph, start, goal):
    stack = [start]
    parent = {start: None}
    while stack:
        node = stack.pop()
        if node == goal:
            break
        for neighbor in graph[node]:
            if neighbor not in parent:
                parent[neighbor] = node
                stack.append(neighbor)
    if goal not in parent:
        return None
    path, cur = [], goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return path[::-1]

if __name__ == "__main__":
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["E"], "D": [], "E": []}
    print(dfs(graph, "A", "E"))
