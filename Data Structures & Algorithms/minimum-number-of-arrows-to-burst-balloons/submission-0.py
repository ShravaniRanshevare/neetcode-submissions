class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        #intersection point ALWAYS END POINT
        arrows = 1
        points.sort(key= lambda x : x[1])
        a = points[0][1]
        for b in points[1:]:
            if b[0] > a:
                a = b[1]
                arrows += 1
            
        
        return arrows 
            
