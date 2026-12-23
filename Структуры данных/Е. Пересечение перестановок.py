import sys

input = sys.stdin.buffer.readline

n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))

pos = [0] * (n + 1)

for i, x in enumerate(a):
    pos[x] = i

b = [pos[x] for x in b]

B = 128
k = (n + B - 1) // B

tree = [0] * (k + 1)


def update(i, mask):
    while i <= k:
        tree[i] ^= mask
        i += i & -i


def prefix(i):
    res = 0
    while i:
        res ^= tree[i]
        i -= i & -i
    return res


# Построение дерева
for i in range(k):
    mask = 0

    for j in range(i * B, min(n, (i + 1) * B)):
        mask |= 1 << b[j]

    update(i + 1, mask)


ans = []

for _ in range(m):
    q = list(map(int, input().split()))

    if q[0] == 1:
        _, la, ra, lb, rb = q

        la -= 1
        lb -= 1

        l = (lb + B - 1) // B
        r = rb // B

        cnt = 0

        if l >= r:
            for i in range(lb, rb):
                cnt += la <= b[i] < ra
        else:
            # Левый неполный блок
            for i in range(lb, l * B):
                cnt += la <= b[i] < ra

            # Правый неполный блок
            for i in range(r * B, rb):
                cnt += la <= b[i] < ra

            # Полные блоки
            mask = prefix(r) ^ prefix(l)
            mask = (mask >> la) & ((1 << (ra - la)) - 1)

            cnt += mask.bit_count()

        ans.append(str(cnt))

    else:
        _, x, y = q

        x -= 1
        y -= 1

        bx = x // B
        by = y // B

        if bx != by:
            mask = (1 << b[x]) | (1 << b[y])

            update(bx + 1, mask)
            update(by + 1, mask)

        b[x], b[y] = b[y], b[x]

sys.stdout.write('\n'.join(ans))