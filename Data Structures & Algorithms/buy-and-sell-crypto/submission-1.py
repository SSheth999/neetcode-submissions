class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # uve gotta find the min 
        # and then keep computing price - min and then keeping the max profit 
        min = float('inf')
        max_profit = 0

        for price in prices:
            if price-min > max_profit:
                max_profit = price-min
            
            if price < min:
                min = price
        
        return max_profit


