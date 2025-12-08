import heapq

def a_star(grid, start, goal):
    # heuristic: Manhattan distance
    def h(a, b): return abs(a[0]-b[0]) + abs(a[1]-b[1])
    
    queue = [(h(start, goal), 0, start, [])] # (f, g, current, path)
    visited = set()

    while queue:
        f, g, curr, path = heapq.heappop(queue)
        if curr in visited: continue
        visited.add(curr)
        path = path + [curr]
        if curr == goal: return path

        for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]: # neighbors
            nr, nc = curr[0]+dr, curr[1]+dc
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]) and grid[nr][nc] == 0:
                new_g = g + 1
                heapq.heappush(queue, (new_g + h((nr,nc), goal), new_g, (nr,nc), path))
    return None

# 0=walkable, 1=obstacle
grid = [[0, 0, 0], [1, 1, 0], [0, 0, 0]]
print(f"A* Path: {a_star(grid, (0,0), (2,2))}")