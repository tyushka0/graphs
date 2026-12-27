class Solution:
    def accountsMerge(self, accounts):
        parent = {}
        size = {}

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            a, b = find(a), find(b)
            if a == b:
                return
            if size[a] < size[b]:
                a, b = b, a
            parent[b] = a
            size[a] += size[b]

        for account in accounts:
            for email in account[1:]:
                if email not in parent:
                    parent[email] = email
                    size[email] = 1
                union(account[1], email)

        groups = {}
        for email in parent:
            groups.setdefault(find(email), []).append(email)

        # Выводим каждую группу один раз, в порядке первого появления.
        result = []
        for account in accounts:
            if len(account) == 1:
                result.append([account[0]])
                continue
            root = find(account[1])
            if root in groups:
                result.append([account[0]] + sorted(groups.pop(root)))
        return result


if __name__ == "__main__":
    accounts = [
        ["John", "a@mail.com", "b@mail.com"],
        ["John", "b@mail.com", "c@mail.com"],
        ["Mary", "d@mail.com"],
        ["John", "e@mail.com"]
    ]
    print(Solution().accountsMerge(accounts))
