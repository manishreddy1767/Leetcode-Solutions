import math
class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        s = 1
        if num==1:
            return False
        for i in range(2,math.isqrt(num)+1):
            if num%i==0:
                s+=i
                s+=num//i
        return s==num
        