from collections import deque

n = int(input())
names = [input() for _ in range(n)]

graph = [set() for _ in range(26)]
indegree = [0] * 26

for i in range(n - 1):
    s = names[i]
    t = names[i + 1]

    for a, b in zip(s, t):
        if a != b:
            u = ord(a) - ord('a')
            v = ord(b) - ord('a')

            if v not in graph[u]:
                graph[u].add(v)
                indegree[v] += 1
            break
    else:
        if len(s) > len(t):
            print('Impossible')
            exit()

q = deque(i for i in range(26) if indegree[i] == 0)
result = []

while q:
    u = q.popleft()
    result.append(chr(u + ord('a')))

    for v in graph[u]:
        indegree[v] -= 1
        if indegree[v] == 0:
            q.append(v)

if len(result) != 26:
    print('Impossible')
else:
    print(''.join(result))