from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = Counter(s)
        c = 0
        while len(d)>k:
            x = min(d,key = d.get)
            c+=d[x]
            del d[x]
        return c
