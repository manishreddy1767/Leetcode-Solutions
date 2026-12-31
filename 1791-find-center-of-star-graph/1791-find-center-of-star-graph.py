class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d = {}
        for i in edges:
            d[i[0]] = d.get(i[0],0)+1
            d[i[1]] = d.get(i[1],0)+1
        return max(d,key = d.get)