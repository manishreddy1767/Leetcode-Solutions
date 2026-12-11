from collections import Counter

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        d = Counter()
        d[0] = 1
        pf = 0
        c = 0
        for num in nums:
            pf += num
            if pf - k in d:
                c += d[pf - k]
            d[pf] += 1
        return c