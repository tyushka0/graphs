n = int(input())
x, y = [], []

for _ in range(n):
    a, b = map(int, input().split())
    x.append(a)
    y.append(b)

c = list(map(int, input().split()))
k = list(map(int, input().split()))

dist = c[:]
parent = [-1] * n
remaining = list(range(n))
stations = []
edges = []
ans = 0

for _ in range(n):
    v = min(remaining, key=dist.__getitem__)
    remaining.remove(v)
    ans += dist[v]

    if parent[v] == -1:
        stations.append(v + 1)
    else:
        edges.append((parent[v] + 1, v + 1))

    xv, yv, kv = x[v], y[v], k[v]

    for u in remaining:
        w = (kv + k[u]) * (abs(xv - x[u]) + abs(yv - y[u]))
        if w < dist[u]:
            dist[u] = w
            parent[u] = v

print(ans)
print(len(stations))
print(*stations)
print(len(edges))
for a, b in edges:
    print(a, b)