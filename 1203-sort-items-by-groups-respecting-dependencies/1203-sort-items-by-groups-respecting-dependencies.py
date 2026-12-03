class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        from collections import deque

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        group_graph = [[] for i in range(m)]
        item_graph = [[] for i in range(n)]

        group_indegree = [0] * m
        item_indegree = [0] * n

        for i in range(n):
            for before in beforeItems[i]:

                if group[i] == group[before]:
                    item_graph[before].append(i)
                    item_indegree[i] += 1

                else:
                    group_graph[group[before]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree):

            queue = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(result) != len(indegree):
                return []

            return result

        sorted_groups = topo_sort(group_graph, group_indegree)

        if not sorted_groups:
            return []

        sorted_items = topo_sort(item_graph, item_indegree)

        if not sorted_items:
            return []

        group_items = [[] for i in range(m)]

        for item in sorted_items:
            group_items[group[item]].append(item)

        answer = []

        for g in sorted_groups:
            answer.extend(group_items[g])

        return answer
        