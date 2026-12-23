from itertools import accumulate

n = int(input())
v = list(map(int, input().split()))

p1 = [0] + list(accumulate(v))
p2 = [0] + list(accumulate(sorted(v)))

m = int(input())

for _ in range(m):
    t, l, r = map(int, input().split())
    p = p1 if t == 1 else p2
    print(p[r] - p[l - 1])