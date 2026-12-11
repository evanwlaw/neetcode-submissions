class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        """
        23  2   4   6   7 k = 6

        23+2 = 25 % 6 = 1
        23+2+4 = 29 % 6 = 5
        23+2+4+6 = 35 % 6 = 5

        len of subarray is at least 2
        """

        remainderMap = {0:-1} # remainder : idx of first seen
        runningTotal = 0

        for i, v in enumerate(nums):
            runningTotal += v
            remainder = runningTotal % k

            if remainder in remainderMap and i - remainderMap[remainder] >= 2:
                return True
            elif remainder not in remainderMap:
                remainderMap[remainder] = i
        return False
                
            
