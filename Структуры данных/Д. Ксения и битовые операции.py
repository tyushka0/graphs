import sys

input = sys.stdin.buffer.readline

def main():
    n, m = map(int, input().split())
    size = 1 << n
    tree = [0] * size + list(map(int, input().split()))

    start = size >> 1
    while start:
        for i in range(start, start << 1):
            tree[i] = tree[i << 1] | tree[i << 1 | 1]
        start >>= 1
        if start:
            for i in range(start, start << 1):
                tree[i] = tree[i << 1] ^ tree[i << 1 | 1]
            start >>= 1

    ans = []
    for _ in range(m):
        p, b = map(int, input().split())
        i = size + p - 1
        tree[i] = b

        while i > 1:
            i >>= 1
            tree[i] = tree[i << 1] | tree[i << 1 | 1]
            if i == 1:
                break
            i >>= 1
            tree[i] = tree[i << 1] ^ tree[i << 1 | 1]

        ans.append(str(tree[1]))

    sys.stdout.write("\n".join(ans))

main()
