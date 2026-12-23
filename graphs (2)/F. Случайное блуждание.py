import sys
from decimal import Decimal, getcontext

MOD = 998244353
t = int(input())
q = [int(input()) for _ in range(t)]
N = max(q) // 2 + 1
W = 23
getcontext().prec = W * (2 * N + 1)
getcontext().Emax = getcontext().prec


def mul_part(a, b, start, count):
    A = Decimal(''.join(f'{v:023d}' for v in reversed(a)))
    B = Decimal(''.join(f'{v:023d}' for v in reversed(b)))
    s = str(A * B).zfill(W * (start + count))
    end = len(s) - W * start
    return [int(s[i-W:i]) % MOD
            for i in range(end, end - W * count, -W)]


p = [1] * N
inv = [0] * N
if N > 1:
    inv[1] = 1

v = 1
half = (MOD + 1) // 2

for i in range(1, N):
    if i > 1:
        inv[i] = MOD - MOD // i * inv[MOD % i] % MOD
    v = v * (2*i - 1) * inv[i] * half % MOD
    p[i] = v * v % MOD

g = [1]

while len(g) < N:
    m = len(g)
    k = min(2*m, N)

    h = mul_part(p[:k], g, m, k-m)
    t = mul_part(g[:k-m], h, 0, k-m)
    g.extend((-x) % MOD for x in t)

s, w = 0, 0

for i in range(N):
    s = (s + g[i]) % MOD
    w = (w + i*g[i]) % MOD
    p[i] = s
    inv[i] = w

print('\n'.join(str(((n+1)*p[n//2] - 2*inv[n//2]) % MOD)
                for n in q))