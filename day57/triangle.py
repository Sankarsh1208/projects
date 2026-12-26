class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n = len(triangle)
        for i in range(n):
            for j in range(i+1):
                if (i, j) == (0, 0):
                    continue
                elif j == 0:
                    triangle[i][j]+=triangle[i-1][0]
                elif j == i:
                    triangle[i][j]+=triangle[i-1][j-1]
                else:
                    triangle[i][j]+=min(triangle[i-1][j-1], triangle[i-1][j])
        print(triangle[n-1])
        return min(triangle[n-1])