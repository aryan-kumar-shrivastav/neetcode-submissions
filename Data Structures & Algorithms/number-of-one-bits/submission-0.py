class Solution:
    def hammingWeight(self, n: int) -> int:
        if n == 0:
            return 0
        
        bits = []
        while n > 0:
            bits.append(str(n % 2))
            n //= 2
            
        return bits.count('1')
