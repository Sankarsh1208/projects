class Solution:
    def maxDistance(self, grid: list[list[int]]) -> int:
        if not grid or not grid[0]:
            return -1
        m, n = len(grid), len(grid[0])
        q = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    q.append((i, j))
        if not q or len(q) == n*n:
            return -1
        dire = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        maxv = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in dire:
                    row, col = r+dr, c+dc
                    if 0<=row<m and 0<=col<n and grid[row][col]==0:
                        q.append((row, col))
                        grid[row][col] = 1
            maxv+=1        
        return maxv-1