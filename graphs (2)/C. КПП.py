import sys
input = sys.stdin.readline
MOD = 10**9 + 7

n = int(input())
cost = list(map(int, input().split()))
m = int(input())

g = [[] for _ in range(n)]
rg = [[] for _ in range(n)]

for _ in range(m):
    u, v = map(int, input().split())
    u -= 1
    v -= 1
    g[u].append(v)
    rg[v].append(u)

# Первый обход: порядок выхода из вершин
used = [False] * n
order = []

for i in range(n):
    if used[i]:
        continue
    stack = [i]
    while stack:
        v = stack.pop()
        if v < 0:
            order.append(~v)
        elif not used[v]:
            used[v] = True
            stack.append(~v)
            for u in g[v]:
                if not used[u]:
                    stack.append(u)

# Второй обход по обратному графу
used = [False] * n
ans = 0
ways = 1

for i in reversed(order):
    if used[i]:
        continue

    stack = [i]
    used[i] = True
    mn = float('inf')
    cnt = 0

    while stack:
        v = stack.pop()

        if cost[v] < mn:
            mn = cost[v]
            cnt = 1
        elif cost[v] == mn:
            cnt += 1

        for u in rg[v]:
            if not used[u]:
                used[u] = True
                stack.append(u)

    ans += mn
    ways = ways * cnt % MOD

print(ans, ways)