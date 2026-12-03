class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        """
        000
        001
        010
        100

        n = 3 = 100
        """
        xorr = n = len(nums)

        for i in range(n):
            xorr ^= i
            xorr ^= nums[i]
        return xorr

