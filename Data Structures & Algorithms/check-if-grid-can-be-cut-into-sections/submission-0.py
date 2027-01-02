class Solution:
    def checkValidCuts(self, n: int, rectangles: List[List[int]]) -> bool:
        for axis in (0,1):
            events = []
            for rect in rectangles:
                events.append((rect[axis],1))
                events.append((rect[axis+2],-1))
            
            events.sort()

            active = 0
            sections = 0
            for _,delta in events:
                if delta == 1 and active == 0:
                    sections += 1
                    if sections >= 3:
                        return True
                active += delta
        return False
        
