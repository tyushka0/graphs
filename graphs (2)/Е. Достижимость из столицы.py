import sys
sys.setrecursionlimit(20000)
input = sys.stdin.readline

n, m, s = map(int, input().split())
s -= 1

g = [[] for _ in range(n)]
rg = [[] for _ in range(n)]

for _ in range(m):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    g[u].append(v)
    rg[v].append(u)

used = [False] * n
order = []

def dfs(v):
    used[v] = True
    for u in g[v]:
        if not used[u]:
            dfs(u)
    order.append(v)

for v in range(n):
    if not used[v]:
        dfs(v)

comp = [-1] * n

def dfs2(v, c):
    comp[v] = c
    for u in rg[v]:
        if comp[u] == -1:
            dfs2(u, c)

cnt = 0
for v in reversed(order):
    if comp[v] == -1:
        dfs2(v, cnt)
        cnt += 1

# Входящие рёбра между компонентами
indegree = [0] * cnt
for v in range(n):
    for u in g[v]:
        if comp[v] != comp[u]:
            indegree[comp[u]] += 1

ans = 0
for c in range(cnt):
    if indegree[c] == 0 and c != comp[s]:
        ans += 1

print(ans)