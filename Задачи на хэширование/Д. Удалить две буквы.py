import sys

input = sys.stdin.readline

MOD1 = 10 ** 9 + 7
MOD2 = 10 ** 9 + 9
P = 31

t = int(input())

for _ in range(t):
    n = int(input())
    s = input().strip()

    a = [ord(c) - ord('a') + 1 for c in s]

    h1 = 0
    h2 = 0

    # Хеш строки без первых двух символов
    for i in range(n - 1, 1, -1):
        h1 = (h1 * P + a[i]) % MOD1
        h2 = (h2 * P + a[i]) % MOD2

    hashes = set()
    hashes.add((h1, h2))

    p1 = 1
    p2 = 1

    # Сдвигаем удаляемую пару вправо
    for i in range(n - 2):
        diff = a[i] - a[i + 2]

        h1 = (h1 + diff * p1) % MOD1
        h2 = (h2 + diff * p2) % MOD2

        hashes.add((h1, h2))

        p1 = (p1 * P) % MOD1
        p2 = (p2 * P) % MOD2

    print(len(hashes))