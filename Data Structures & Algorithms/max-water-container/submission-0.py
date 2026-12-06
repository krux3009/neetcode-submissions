class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        best = 0
        while l < r:
            if heights[l] >= heights[r]:
                volume = heights[r] * (r-l)
                best = max(best, volume)
                r -= 1
            else:
                volume = heights[l] * (r-l)
                best = max(best, volume)
                l += 1
        return best