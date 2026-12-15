class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        oddEven = [1,0]
        prefix = 0
        output = 0
        MOD = 10 ** 9 + 7

        for n in arr:
            prefix = (prefix + n) % 2
            output = (output + oddEven[1 - prefix]) % MOD
            oddEven[prefix] += 1
        return output