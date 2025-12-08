from collections import deque

start = input("Enter start (example 123405678): ")
goal = "123456780"
moves = {
    0:[1,3], 1:[0,2,4], 2:[1,5],
    3:[0,4,6], 4:[1,3,5,7], 5:[2,4,8],
    6:[3,7], 7:[4,6,8], 8:[5,7]
}
q = deque([start])
visited = {start: None}

while q:
    cur = q.popleft()

    if cur == goal:
        print("Solved!")
        path = []
        while cur:
            path.append(cur)
            cur = visited[cur]
        for p in reversed(path):
            print(p[:3])
            print(p[3:6])
            print( p[6:]) 

            print(sep="\n")
            print()
        break

    zero = cur.index("0")

    for m in moves[zero]:
        s = list(cur)
        s[zero], s[m] = s[m], s[zero]
        new = "".join(s)

        if new not in visited:
            visited[new] = cur
            q.append(new)
else:
    print("Unsolvable Puzzle.")