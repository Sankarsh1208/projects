class Solution:
    def minReorder(self, n: int, connections: list[list[int]]) -> int:
        adj = [[] for _ in range(n)]
        for a, b in connections:
            adj[a].append((b, 1))
            adj[b].append((a, 0))
        count = 0
        def dfs(node, parent):
            nonlocal count
            for nei, cost in adj[node]:
                if nei == parent:
                    continue
                count += cost
                dfs(nei, node)
        dfs(0, -1)
        return count