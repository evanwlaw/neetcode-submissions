class Solution:
    def reverseBits(self, n: int) -> int:
        """
        bit ops:
            to insert, OR | it. 
                1. shift first to left. 101 >> 1
                2. OR it. so insert 1 -> 101 >> 1 | 1 -> 1011
                          so insert 0 -> 101 >> 1 | 0 -> 1010
            to get, AND & it with 1
                1 & 1 -> 1
                0 & 1 -> 0
        """
        res = 0
        for i in range(32):
            res = res << 1 
            res = res | (n & 1)
            n >>= 1
        return res