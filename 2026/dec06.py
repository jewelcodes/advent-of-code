# Dec 6 part 1
from collections import deque

graph = {}
with open("inputs/dec6.txt") as f:
    for line in f:
        node, neighbors = line.strip().split("-")
        node = int(node)

        graph.setdefault(node, [])
        for n in map(int, neighbors.split(",")):
            graph.setdefault(n, []).append(node)
            graph[node].append(n)

def bfs(start):
    distances = {start: 0}
    q = deque([start])

    while q:
        node = q.popleft()
        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                q.append(neighbor)

    return distances

print(min(graph, key=lambda n: max(bfs(n).values())))

# Dec 6 part 2
corners = [n for n in graph if len(graph[n]) == 2]

for a in corners:   # I'm actually embarrassed by how bad this is...
    for b in corners:
        for c in corners:
            da, db, dc = bfs(a), bfs(b), bfs(c)
            coords = {
                n: ((da[n] - db[n] + 40) // 2,
                    (da[n] - dc[n] + 40) // 2)
                for n in graph
            }

            x, y = coords[1]
            if (coords[2][0] - x, coords[2][1] - y) == (-18, 29) \
                and (coords[3][0] - x, coords[3][1] - y) == (9, 5):
                print((coords[2026][0] - x + 47,
                       coords[2026][1] - y + 30))
