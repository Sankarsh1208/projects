class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        maxn = max(nums)
        sumn = [0]*(maxn+1)
        for num in nums:
            sumn[num]+=num
        pre2 = 0
        pre1 = sumn[1]
        for i in range(2, maxn+1):
            curr = max(sumn[i]+ pre2, pre1)
            pre2 = pre1
            pre1 = curr
        return pre1
