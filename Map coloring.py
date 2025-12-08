def solve_coloring(graph, colors, nodes, assignment={}):
    if len(assignment) == len(nodes): return assignment

    node = nodes[len(assignment)] # Pick next node
    for color in colors:
        # Check if color is safe
        if all(assignment.get(neigh) != color for neigh in graph[node]):
            assignment[node] = color
            if solve_coloring(graph, colors, nodes, assignment): return assignment
            del assignment[node] # Backtrack
    return None

graph = {'A':['B','C'], 'B':['A','C'], 'C':['A','B']} # A triangle graph
colors = ['Red', 'Green', 'Blue']
print(solve_coloring(graph, colors, list(graph.keys())))