class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        m = 0
        while i < j:
            if heights[i] >= heights[j]:
                m = max(m,(j-i)*min(heights[i],heights[j]))
                j-=1
                 
            else:
                m = max(m,(j-i)*min(heights[i],heights[j]))
                i+=1
        return m