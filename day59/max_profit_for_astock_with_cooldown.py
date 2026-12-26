class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        if n<2:
            return 0
        buy, sell, prev_buy, prev_sell = -prices[0], 0, 0, 0
        for price in prices:
            prev_buy = buy
            buy = max(prev_sell-price, prev_buy)
            prev_sell = sell
            sell = max(prev_buy+price, prev_sell)
        return sell