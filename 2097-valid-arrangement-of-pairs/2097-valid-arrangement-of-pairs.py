class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = {}
        indegree = {}
        outdegree = {}

        for start, end in pairs:
            if start not in graph:
                graph[start] = []

            graph[start].append(end)

            outdegree[start] = outdegree.get(start, 0) + 1
            indegree[end] = indegree.get(end, 0) + 1

        start_node = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree.get(node, 0) == 1:
                start_node = node
                break

        stack = [start_node]
        path = []

        while stack:
            node = stack[-1]

            if graph.get(node):
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        path.reverse()

        result = []

        for i in range(len(path) - 1):
            result.append([path[i], path[i + 1]])

        return result
