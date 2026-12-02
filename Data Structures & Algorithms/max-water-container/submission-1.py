class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0 # 1
        r = len(heights) - 1 # 1
        maxWater = 0 # 36

        while l < r:
            # Calculate current water level with l,r 
            currWater = (min(heights[l], heights[r])) * (r - l) # 36
            # 2 * 1 = 2
            
            maxWater = max(currWater, maxWater) 

            # move the pointer container the smaller height
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return maxWater



            



