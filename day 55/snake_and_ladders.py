
from collections import deque

class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n = len(board)
        q = deque()
        q.append((1, 0))
        vis = set()
        vis.add(1)
        while q:
            x, moves = q.popleft()
            if x == n*n:
                return moves
            for i in range(1, 7):
                t = x + i
                if t > n*n:
                    continue
                row = (t-1)//n
                col = (t-1)%n
                if row % 2 == 1:
                    col = n-1-col
                f = board[n-1-row][col]
                if f != -1:
                    t = f
                if t not in vis:
                    vis.add(t)
                    q.append((t, moves+1))
        return -1
