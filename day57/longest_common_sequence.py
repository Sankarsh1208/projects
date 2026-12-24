class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = [0]*len(text1)
        for c in text2:
            curr = 0
            for i, val in enumerate(dp):
                if curr<val:
                    curr = val
                elif c == text1[i]:
                    dp[i] = curr+1
        return max(dp)