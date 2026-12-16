class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        max_water = 0
        left = 0
        right = n-1
        while left < right:
            if heights[left] > heights[right]:
                 current_water = (heights[right]*(right - left))
                 right-=1

            else:
                 current_water = (heights[left]*(right - left))
                 left +=1
            
            if current_water > max_water:
                max_water = current_water
        return max_water
          

        