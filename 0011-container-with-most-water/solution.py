class Solution:
    def maxArea(self, height: list[int]) -> int:
 
        w, l, r = 0, 0, len(height)-1

        while l < r:
            h, b = min(height[l], height[r]), r-l
            p = h*b
            w = max(w,p)
            
            if height[l] < height[r]:
                l += 1 
            else:
                r -= 1
        return w 


        