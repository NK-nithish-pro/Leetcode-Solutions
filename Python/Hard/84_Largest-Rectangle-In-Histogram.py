class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:

        waiting=[]
        i=0
        max_area=0
        area=0
        width=1
        while i<len(heights):
            while waiting!=[] and heights[i]<heights[waiting[-1]]:
                area=heights[waiting[-1]]
                waiting.pop()
                if waiting!=[]:
                    width=i-waiting[-1]-1
                else:
                    width=i
                area*=width
                if area>max_area:
                    max_area=area
            
                
            

            waiting.append(i)
            
            
            i+=1
        
        r=len(heights)
        while waiting!=[]:
            
            area=heights[waiting[-1]]
            waiting.pop()
            if waiting!=[]:
                width=r-waiting[-1]-1
            else:
                width=r
            area*=width
            if area>max_area:
                max_area=area
            
        return max_area
