class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        """
        find overlap -> reutn min number of ints needed to remove
        1   2   3   4 
        -----
            ---------
        -------------

        so we want to put the most nonoverlap first -> sort by end of ints
        
        track the last valid interval
        overlap if validInt[end] > interval[curr][start] 
        """

        intervals.sort(key=lambda x:x[1])
        validInt = intervals[0]
        output = 0

        for i in range(1, len(intervals)):
            if validInt[1] > intervals[i][0]:
                output += 1
            else: # no overlap, update last valid interval
                validInt = intervals[i]
        return output

            

