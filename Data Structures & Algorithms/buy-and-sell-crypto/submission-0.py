class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowestPrice=prices[0]
        highestProfit=0

        for i in range(len(prices)):
            lowestPrice=min(lowestPrice, prices[i])
            profit=prices[i]-lowestPrice
            highestProfit=max(highestProfit, profit)
        return highestProfit
        