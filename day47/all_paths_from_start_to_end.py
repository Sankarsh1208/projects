class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        res = []
        n = len(graph)
        def dfs(i):
            if i == n-1:
                temp.append(i)
                res.append(temp.copy())
                temp.pop()
                return 
            temp.append(i)
            for node in graph[i]:
                dfs(node)
            temp.pop()
            return
        temp = []
        dfs(0)
        return res