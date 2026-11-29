class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        """
        nums1 = [1,4]
        nums2 = [2,3,5,6,7]

                    LEFT    |     RIGHT
        nums1        1      |   4 
        nums2        2  3   |   5   6   7
        return 4

        put median on the first on the right
        """
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        totalElements = len(nums1) + len(nums2)
        halfElements = totalElements // 2

        l1, r1 = 0, len(nums1) - 1

        while True:
            n1Mid = l1 + (r1 - l1) // 2
            n2Mid = halfElements - (n1Mid + 1) - 1

            n1Left = nums1[n1Mid] if n1Mid >= 0 else float("-inf")
            n1Right = nums1[n1Mid + 1] if n1Mid + 1 < len(nums1) else float("inf")

            n2Left = nums2[n2Mid] if n2Mid >= 0 else float("-inf")
            n2Right = nums2[n2Mid + 1] if n2Mid + 1 < len(nums2) else float("inf")

            if max(n1Left, n2Left) <= min(n1Right, n2Right):
                if totalElements % 2:
                    return min(n1Right, n2Right)
                else:
                    return (max(n1Left, n2Left) + min(n1Right, n2Right)) / 2
            elif n1Left > n2Right:
                r1 = n1Mid - 1
            else:
                l1 = n1Mid + 1