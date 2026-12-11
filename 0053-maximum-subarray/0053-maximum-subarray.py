class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr = nums[0]
        maxs = nums[0]
        for i in range(1,len(nums)):
            curr = max(curr+nums[i],nums[i])
            maxs = max(maxs,curr)
        return maxs