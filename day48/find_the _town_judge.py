class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        trusting = [0]*(n+1)
        trusted = [0]*(n+1)

        for i, j in trust:
            trusting[i]+=1
            trusted[j]+=1
        judge = 0
        for i in range(1, n+1):
            if judge!=0 and trusting[i] == 0 and trusted[i] == n-1:
                return -1 
            if judge==0 and trusting[i] == 0 and trusted[i] == n-1:
                judge = i
        
        if judge:
            return judge
        else:
            return -1