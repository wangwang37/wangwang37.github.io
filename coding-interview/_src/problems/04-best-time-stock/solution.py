from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]  # 到今天为止见过的最低价（题目保证至少有 1 天）
        max_profit = 0         # 最大利润；一次都不交易就是 0
        for price in prices:
            # 1. 更新最低价：今天如果更便宜，就记下来当「买入候选」
            if price < min_price:
                min_price = price
            # 2. 假设今天卖出，买入价取「之前的最低价」，能赚多少？
            profit = price - min_price
            # 3. 比历史最好成绩高，就更新
            if profit > max_profit:
                max_profit = profit
        return max_profit


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.maxProfit([7, 1, 5, 3, 6, 4]))  # 输出: 5
    print(s.maxProfit([7, 6, 4, 3, 1]))     # 输出: 0
    print(s.maxProfit([3, 8, 1, 4]))        # 输出: 5
