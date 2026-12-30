class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        area = 0
        while i < j:
            hi = heights[i]
            hj = heights[j]
            width = j-i
            height = min(hi, hj)
            currArea = width * height
            area = max(area, currArea)
            if hi <= hj:
                i += 1
            else: 
                j -= 1
        return area

        