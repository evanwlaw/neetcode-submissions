class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        """
        find how mnay "good subarrays" (contingous sbuarray). needs to be min len 2 and multiple of k   
        
        k = 6
        23  2   4   6   7
        -----
        
        (23 + 2) % 6 = 1
        (23 + 2 + 4) % 6 = 5
        (23 + 2 + 4 + 6) % 6 = 5
        (23 + 2 + 4 + 6 + 7) % 6 = 0

        seed with {0:1} -> if remainder seen before, means we added a multiple of k. so seed no remainder as 1
        
        map -> remainderVal : idx of seen first
        """
        remainderMap = {0:-1}
        runningTotal = 0

        for i,n in enumerate(nums):
            runningTotal += n
            remainder = runningTotal % k

            if remainder in remainderMap and i - remainderMap[remainder] >= 2:
                return True
            elif remainder not in remainderMap:
                remainderMap[remainder] = i
        return False
            