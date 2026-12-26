class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        l = [False]*100
        for i in bulbs:
            l[i-1] = not l[i-1]
        x = []
        for i in range(100):
            if l[i]:
                x.append(i+1)
        return x