def dfs(graphs,start,visited=None):
    if visited is None: visited = set()
    visited.add(start)
    path = [start]
    for neighbor in graph[start]:
        if neighbor not in visited:
            path.extend(dfs(graph, neighbor, visited))
    return path

graph = {'A': ['B', 'C'], 'B': ['D', 'E'], 'C': ['F'], 'D': [], 'E': ['F'], 'F': []}
print(f"DFS Path: {dfs(graph, 'A')}")

