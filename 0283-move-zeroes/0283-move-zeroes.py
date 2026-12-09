class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        n = len(nums)
        slow = 0
        fast = 0
        if n<2:
            return nums
        while slow<n and nums[slow]!=0:
            slow+=1
            fast+=1
        
        while fast<n:
            if nums[fast]==0:
                fast+=1
            else:
                nums[slow],nums[fast] = nums[fast],nums[slow]
                slow+=1
                fast+=1
        return nums

                
                