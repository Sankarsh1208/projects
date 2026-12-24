#union find method:

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        m = len(isConnected[0])
        parent = list(range(n))
        size = [1]*n
        def par(x):
            while x!=parent[x]:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return parent[x]
        def union(u, v):
            pu, pv = par(u), par(v)
            if pu==pv:
                return 
            if size[pu]>size[pv]:
                parent[pv] = pu
            else:
                parent[pu] = pv
            return True

        for i in range(n):
            for j in range(i + 1, n):
                if isConnected[i][j] == 1:
                    union(i, j)

        return sum(1 for i in range(n) if par(i) == i)


#dfs method:

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        count = 0
        n = len(isConnected)
        visited = [False] * n
        for node in range(n):
            if visited[node]:
                continue
            count += 1
            queue = deque([node])
            visited[node] = True
            while queue:
                current = queue.popleft()
                for neighbor in range(n):
                    if isConnected[current][neighbor] == 1 and not visited[neighbor]:
                        queue.append(neighbor)
                        visited[neighbor] = True
        return count