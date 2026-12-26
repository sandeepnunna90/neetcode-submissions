"""

# Definition for an Interval.
class Interval:
    def __init__(self, start: int = None, end: int = None):
        self.start = start
        self.end = end

Capital One Interview - 
Very close: it asks for all the shared free times, while yours wanted the first one that's long enough
"""

class Solution:
    def employeeFreeTime(self, schedule: '[[Interval]]') -> '[Interval]':
        intervals = sorted([i for emp in schedule for i in emp], key=lambda x: x.start)
        ans = []
        prev_end = intervals[0].end
        
        for interval in intervals[1:]:
            if interval.start > prev_end:
                ans.append(Interval(prev_end, interval.start))
            prev_end = max(prev_end, interval.end)
            
        return ans