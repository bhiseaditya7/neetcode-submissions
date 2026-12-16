class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l=0
        r=len(heights)-1
        max1=0

        while l<r:
            min1= min(heights[l], heights[r])
            area = min1* (r-l)
            if heights[l]<= heights[r]:
                l+=1
            else:
                r-=1

            max1= max(area, max1)
            
        return max1
        