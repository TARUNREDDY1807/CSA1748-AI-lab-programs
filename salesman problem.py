import itertools

def solve_tsp(graph, start):
    cities = list(graph.keys())
    cities.remove(start)
    min_path, min_cost = None, float('inf')

    for perm in itertools.permutations(cities):
        path = [start] + list(perm) + [start]
        cost = sum(graph[path[i]][path[i+1]] for i in range(len(path)-1))
        if cost < min_cost:
            min_cost, min_path = cost, path
    return min_path, min_cost

# Distance matrix
graph = {
    'A': {'A':0, 'B':10, 'C':15},
    'B': {'A':10, 'B':0, 'C':35},
    'C': {'A':15, 'B':35, 'C':0}
}
print(solve_tsp(graph, 'C'))