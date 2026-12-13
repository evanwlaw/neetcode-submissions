class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        """
        idea: sum(nums) // 2 -> find sum that's half 
        """
        if sum(nums) % 2: # if it's odd, we cant break into halves
            return False 
        
        target = sum(nums) // 2
        dp = set()
        dp.add(0)

        for i in range(len(nums)):
            nextDP = set()

            for t in dp:
                if (t + nums[i]) == target:
                    return True
                if (t+nums[i] < target):
                    nextDP.add(t + nums[i]) #pick 
                nextDP.add(t) # dont pick
            dp = nextDP
        return False
