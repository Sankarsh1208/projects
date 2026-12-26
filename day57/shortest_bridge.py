class Solution:
    def shortestBridge(self, grid: list[list[int]]) -> int:
        visited = set()
        q = deque()
        def dfs(i, j):
            if i<0 or i>=len(grid) or j<0 or j>=len(grid) or (i, j) in visited:
                return 
            if grid[i][j] == 0:
                return 
            grid[i][j] = 2
            visited.add((i, j))
            q.append((i, j, 0))
            dfs(i+1, j)
            dfs(i-1, j)
            dfs(i, j+1)
            dfs(i, j-1)
        n = len(grid)
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1:
                    break
            if grid[i][j] == 1:
                break
        grid[i][j] = 2
        dfs(i, j)
        dirs = [(1,0), (-1,0), (0,1), (0,-1)]
        while q:
            r, c, moves = q.popleft()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if nr < 0 or nr >= n or nc < 0 or nc >= n:
                    continue
                if (nr, nc) in visited:
                    continue
                if grid[nr][nc] == 1:
                    return moves
                visited.add((nr, nc))
                q.append((nr, nc, moves + 1))
        return 0