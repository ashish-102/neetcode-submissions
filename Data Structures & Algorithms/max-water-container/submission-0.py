class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxWater=0

        left = 0
        right = len(heights)-1


        while left < right:
            mh = min(heights[left], heights[right])
            cal = mh * (right-left)
            maxWater = max(maxWater, cal)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return maxWater