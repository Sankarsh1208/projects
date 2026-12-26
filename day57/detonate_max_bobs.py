class Solution:
    def maximumDetonation(self, bombs: list[list[int]]) -> int:
        n = len(bombs)
        g = defaultdict(list)
        res = 0
        for i in range(len(bombs)):
            for j in range(i + 1, len(bombs)):
                x1, y1, r1 = bombs[i]
                x2, y2, r2 = bombs[j]

                dist = (x1 - x2) ** 2 + (y1 - y2) ** 2
                if dist <= r1 * r1:
                    g[i].append(j)
                if dist <= r2 * r2:
                    g[j].append(i)

        def dfs(i, vis):
            for nei in g[i]:
                if nei not in vis:
                    vis.add(nei)
                    dfs(nei, vis)
        
        for i in range(n):
            vis = set()
            vis.add(i)
            dfs(i, vis)
            res = max(res, len(vis))
        return res