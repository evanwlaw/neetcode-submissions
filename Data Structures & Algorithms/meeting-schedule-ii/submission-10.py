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
        sort by end

        minheap -> holds the end of an interval
        if intervals[i].start >= minHeap[0] (aka end): no conflict
            pop from minheap and push intervals[i].end
        return len of minheap (aka number of rooms)
        
        1   2   3   4   5   6   7   8   9   10
        --------------------------------------
            -----
                    -----
                            ------
                                    ------
        """

        intervals.sort(key=lambda x:x.start)
        minHeap = []
        for inv in intervals:
            if minHeap and inv.start >= minHeap[0]:
                heapq.heappop(minHeap)
            heapq.heappush(minHeap, inv.end)
        return len(minHeap)