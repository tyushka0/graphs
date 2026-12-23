import sys

input = sys.stdin.readline

MOD1 = 10 ** 9 + 7
MOD2 = 10 ** 9 + 9
P = 31


def get_hash(s):
    h1 = 0
    h2 = 0

    for c in reversed(s):
        x = ord(c) - 96

        h1 = (h1 * P + x) % MOD1
        h2 = (h2 * P + x) % MOD2

    return h1, h2


def check(s):
    h1, h2 = get_hash(s)

    p1 = 1
    p2 = 1
    length = len(s)

    for c in s:
        old = ord(c) - 96

        for new in (1, 2, 3):
            if old == new:
                continue

            diff = new - old

            new_h1 = (h1 + diff * p1) % MOD1
            new_h2 = (h2 + diff * p2) % MOD2

            if (length, new_h1, new_h2) in hashes:
                return True

        p1 = (p1 * P) % MOD1
        p2 = (p2 * P) % MOD2

    return False


n, m = map(int, input().split())

hashes = set()

# Сохраняем хеши исходных строк
for _ in range(n):
    s = input().strip()

    h1, h2 = get_hash(s)

    hashes.add((len(s), h1, h2))

# Обрабатываем запросы
for _ in range(m):
    s = input().strip()

    if check(s):
        print("ДА")
    else:
        print("НЕТ")