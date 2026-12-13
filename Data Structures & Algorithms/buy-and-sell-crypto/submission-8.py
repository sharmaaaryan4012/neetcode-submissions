class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minPr = float('inf')
        maxP = 0
        ptr = 0

        while ptr < len(prices):
            curr = prices[ptr]

            minPr = min(curr, minPr)
            potentialP = (curr - minPr) if curr > minPr else 0
            maxP = max(potentialP, maxP)
            ptr += 1

        return maxP