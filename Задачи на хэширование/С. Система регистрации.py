import sys

input = sys.stdin.readline
n = int(input())
users = {}
ans = []

for _ in range(n):
    name = input().strip()
    if name not in users:
        users[name] = 1
        ans.append("OK")
    else:
        ans.append(name + str(users[name]))
        users[name] += 1

sys.stdout.write("\n".join(ans))
