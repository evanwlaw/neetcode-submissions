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
        intervals.sort(key=lambda x:x.start)
        minHeap = [] # store end -> how many rooms we need

        for intv in intervals:
            if minHeap and minHeap[0] <= intv.start: # no overlap
                heapq.heappop(minHeap)
            heapq.heappush(minHeap, intv.end)

        return len(minHeap)

