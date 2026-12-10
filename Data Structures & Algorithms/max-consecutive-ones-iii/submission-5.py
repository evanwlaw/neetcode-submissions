class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        """
        1,1,1,0,0,0,1,1,1,1,0 k = 2
                 ------------
        sliding window
            increase window if our flipped <= k
            while flipped > k:
                if nums[l] == 0:
                    flipped -= 1
                l += 1
            
        """
        flipped = 0
        output = 0
        l = 0

        for r in range(len(nums)):
            if nums[r] == 0:
                flipped += 1
            
            while flipped > k:
                if nums[l] == 0:
                    flipped -= 1
                l += 1
            
            output = max(output, r - l + 1)
        return output