class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        i = edges[0]
        j = edges[1]
        for x in i:
            if x in j:
                return x