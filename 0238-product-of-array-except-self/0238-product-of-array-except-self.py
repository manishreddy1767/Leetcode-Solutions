class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        pro = 1
        c = 0
        for i in nums:
            if i:
                pro*=i
            else:
                c+=1
        if c>1:
            return [0]*len(nums)
        ans = []
        for i in nums:
            if not i:
                ans.append(pro)
            else:
                if c==0:
                    ans.append(pro//i)
                else:
                    ans.append(0)
        return ans