class Solution:
    def findSmallestSetOfVertices(self, n: int, edges: list[list[int]]) -> list[int]:
        ind = [False]*(n)
        for _, b in edges:
            ind[b]=True
        return [i for i in range(n) if ind[i]==False]