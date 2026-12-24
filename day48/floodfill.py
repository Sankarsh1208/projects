class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        if image[sr][sc]==color:
            return image
        self.m = len(image)
        self.n = len(image[0])
        original = image[sr][sc]
        def dfs(i, j):
            nonlocal sr
            nonlocal sc
            nonlocal color
            nonlocal original
            if i<0 or i>=self.m or j<0 or j>=self.n:
                return
            if image[i][j] == original and image[i][j]!=color:
                image[i][j] = color
                dfs(i+1, j)
                dfs(i-1, j)
                dfs(i, j+1)
                dfs(i, j-1)
        dfs(sr, sc)
        return image
