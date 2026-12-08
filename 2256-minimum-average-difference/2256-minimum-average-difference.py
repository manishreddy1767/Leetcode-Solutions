
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        pre = [0] * n
        suf = [0] * n

        pre[0] = nums[0]
        suf[-1] = nums[-1]

        for i in range(1, n):
            pre[i] = pre[i-1] + nums[i]

        for i in range(n-2, -1, -1):
            suf[i] = suf[i+1] + nums[i]

        m = float("inf")
        ans = 0

        for i in range(n):
            avgl = pre[i] // (i+1)

            if i == n-1:
                avgr = 0
            else:
                avgr = suf[i+1] // (n-i-1)

            diff = abs(avgl-avgr)

            if diff < m:
                m = diff
                ans = i

        return ans
