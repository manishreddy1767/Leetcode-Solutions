class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        g = {}
        for i in strs:
            d = {}
            for j in i:
                d[j] = d.get(j, 0) + 1
            key = tuple(sorted(d.items()))
            if key not in g:
                g[key] = [i]
            else:
                g[key].append(i)
        return list(g.values())