class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)
        maxi=mini=res = nums[0]
        for i in range(1, n):
            temp = max(nums[i], maxi*nums[i], mini*nums[i])
            mini = min(nums[i], maxi*nums[i], mini*nums[i])
            maxi = temp
            res = max(res, maxi)
        return res