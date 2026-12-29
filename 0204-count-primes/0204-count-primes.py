from math import isqrt

class Solution:
    def countPrimes(self, n: int) -> int:
        if n <= 2:
            return 0

        prime = bytearray([1]) * n
        prime[0] = prime[1] = 0

        for i in range(2, isqrt(n - 1) + 1):
            if prime[i]:
                prime[i*i:n:i] = bytes((n - 1 - i*i)//i + 1)

        return sum(prime)