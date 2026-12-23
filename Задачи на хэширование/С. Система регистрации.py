import sys

input = sys.stdin.readline

n = int(input())
users = {}

for _ in range(n):
    name = input().strip()

    if name not in users:
        users[name] = 1
        print("ХОРОШО")
    else:
        print(name + str(users[name]))
        users[name] += 1