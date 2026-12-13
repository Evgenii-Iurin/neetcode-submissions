class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1

        res = 0

        while l < r:
            h_left = heights[l]
            h_right = heights[r]

            v = (r - l) * min(h_left, h_right)
            
            print(v)

            res = max(res, v)

            if h_left >= h_right:
                r -= 1
            else:
                l += 1
        
        return res