class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {}
        for i in range(len(nums)):
            if nums[i] not in d:
                d[nums[i]] = i
        for i in operations:
            temp = i[0]
            idx = d[temp]
            nums[idx] = i[1]
            del d[temp]
            d[i[1]] = idx
        return nums