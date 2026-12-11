class Solution:
    def longestCommonPrefix(self, v: List[str]) -> str:
        ans = ""
        if not v:
            return ans

        v.sort()

        for i in range(min(len(v[0]), len(v[-1]))):
            if v[0][i] == v[-1][i]:
                ans += v[0][i]
            else:
                return ans

        return ans