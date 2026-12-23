from collections import defaultdict, Counter

m = int(input())
graph = defaultdict(list)

for _ in range(m):
    a, b = input().split()
    graph[a].append(b)
    graph[b].append(a)

n = len(graph)
print(n)

for x, friends in graph.items():
    if len(friends) == 1:
        d = len(graph[friends[0]]) - 1
        print(x, d if d > 0 else n - 2)
        continue

    cnt = Counter()

    for z in friends:
        cnt.update(graph[z])

    cnt.pop(x, None)
    for z in friends:
        cnt.pop(z, None)

    if cnt:
        mx = max(cnt.values())
        ans = sum(v == mx for v in cnt.values())
    else:
        ans = n - len(friends) - 1

    print(x, ans)