class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        mx = 0
        i = 0
        j = i + 1
        while j < len(prices):
            if prices[j] > prices[i]:
                mx = max(mx,prices[j] - prices[i])
                j+=1
            else:
                i = j
                j = i + 1
        return mx