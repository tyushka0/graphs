import sys
input = sys.stdin.readline

n, m = map(int, input().split())
N = 1 << n

a = list(map(int, input().split()))
tree = [0] * N + a

# Построение дерева снизу вверх
size = N // 2
use_or = True

while size > 0:
    for i in range(size, 2 * size):
        if use_or:
            tree[i] = tree[2*i] | tree[2*i+1]
        else:
            tree[i] = tree[2*i] ^ tree[2*i+1]
    use_or = not use_or
    size //= 2

ans = []

for _ in range(m):
    p, b = map(int, input().split())
    i = N + p - 1
    tree[i] = b
    i //= 2
    use_or = True

    while i > 0:
        if use_or:
            tree[i] = tree[2*i] | tree[2*i+1]
        else:
            tree[i] = tree[2*i] ^ tree[2*i+1]
        use_or = not use_or
        i //= 2

    ans.append(str(tree[1]))

print('\n'.join(ans))