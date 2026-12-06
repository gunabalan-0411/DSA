class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # 2,10,1,3
        min_price = float('inf')
        max_profit = 0
        for price in prices:
            # always shift to the lowest possible value
            # we wouldn't miss the maxprofit as we are saving it below.
            if price < min_price:
                min_price = price

            cur_profit = price - min_price
            if cur_profit > max_profit:
                max_profit = cur_profit
        return max_profit

