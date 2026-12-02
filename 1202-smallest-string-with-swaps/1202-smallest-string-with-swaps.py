
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            root_a = find(a)
            root_b = find(b)

            if root_a != root_b:
                parent[root_a] = root_b

        for a, b in pairs:
            union(a, b)

        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        for root in groups:
            groups[root].sort(reverse=True)

        result = []

        for i in range(n):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)
