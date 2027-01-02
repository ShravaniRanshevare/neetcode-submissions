class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        starts = sorted(interval[0] for interval in intervals)
        ends = sorted(interval[1] for interval in intervals)
        j = 0
        res = 0
        for i,start in enumerate(starts):
            if ends[j] < start:
                j += 1
            res = max(res, i-j+1)
        return res
            

