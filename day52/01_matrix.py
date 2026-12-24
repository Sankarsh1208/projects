class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        if not mat or not mat[0]:
            return []
        m, n = len(mat), len(mat[0])
        q = deque()
        for i in range(m):
            for j in range(n):
                if mat[i][j] == 0:
                    q.append((i, j))
                else:
                    mat[i][j] = m*n
        dire = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while q:
            row, col = q.popleft()
            for dr, dc in dire:
                r, c = row+dr, col+dc
                if 0<=r<m and 0<=c<n and mat[r][c]>mat[row][col]+1:
                    q.append((r, c))
                    mat[r][c] = mat[row][col]+1
        return mat