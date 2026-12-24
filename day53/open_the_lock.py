class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        deadends = set(deadends)
        if '0000' in deadends:
            return -1 
        q = deque([('0000', 0)])
        vis = set('0000')

        while q:
            curr, moves = q.popleft()
            if curr == target:
                return moves
            for i in range(4):
                for key in [-1, 1]:
                    new = (int(curr[i])+key)%10
                    newn = curr[:i] + str(new) + curr[i+1:]
                    if newn not in vis and newn not in deadends:
                        vis.add(newn)
                        q.append((newn, moves+1))
        return -1