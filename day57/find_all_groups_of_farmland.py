class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        res = []

        for i in range(len(land)):
            for j in range(len(land[0])):
                if land[i][j] == 1:
                    if i > 0 and land[i-1][j] == 1:
                        continue
                    if j > 0 and land[i][j-1] == 1:
                        continue
                    r, c = i, j
                    while r+1 < len(land) and land[r+1][j] == 1:
                        r += 1
                    while c+1 < len(land[0]) and land[i][c+1] == 1:
                        c += 1
                    res.append([i, j, r, c])
        return res