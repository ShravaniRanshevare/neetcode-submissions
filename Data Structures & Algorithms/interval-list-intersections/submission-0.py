class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        if not firstList or not secondList:
            return []
        
        l = 0 #f
        r = 0 #s
        res = []
        #still double loop solution so one interval can only have intersections when end elem is within range  
        while l<len(firstList) and r < len(secondList):
            startA,endA = firstList[l]
            startB,endB = secondList[r]
            start = max(startA,startB)
            end = min(endA,endB)
            if start <= end:
                res.append([start,end])
            
            if endA < endB:
                l += 1
            else:
                r += 1
            
        return res 
        