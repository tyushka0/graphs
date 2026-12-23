import sys

input = sys.stdin.readline

t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    count = {}
    ans = 0

    for i in range(n):
        key = a[i] - i

        if key in count:
            ans += count[key]
            count[key] += 1
        else:
            count[key] = 1

    print(ans)