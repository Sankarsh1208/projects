class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        dp = [0]*(target+1)
        dp[0] = 1
        nums.sort()
        for i in range(1, target+1):
            for x in nums:
                if i-x < 0:
                    break
                dp[i]+=dp[i-x]

        return dp[-1]