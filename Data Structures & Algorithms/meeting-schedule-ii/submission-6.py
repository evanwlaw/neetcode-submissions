import heapq
"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        """
        return min rooms to schedul all meetings

        Input: intervals = [(0,40),(5,10),(15,20)]
        Output: 2

        by default there's at least 1 room
        

        """
        intervals.sort(key=lambda x:x.start)
        minHeap = [] # store end -> how many rooms we need


        for intv in intervals:
            if minHeap and minHeap[0] <= intv.start: # no overlap
                heapq.heappop(minHeap)
            heapq.heappush(minHeap, intv.end)

        return len(minHeap)

