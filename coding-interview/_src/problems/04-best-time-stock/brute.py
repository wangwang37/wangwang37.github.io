from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        max_profit = 0  # 不交易就是 0，所以从 0 开始
        # 第 i 天买入
        for i in range(n):
            # 第 j 天卖出：必须在买入之后，所以 j 从 i + 1 开始
            for j in range(i + 1, n):
                profit = prices[j] - prices[i]
                if profit > max_profit:
                    max_profit = profit
        return max_profit


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.maxProfit([7, 1, 5, 3, 6, 4]))  # 输出: 5
    print(s.maxProfit([7, 6, 4, 3, 1]))     # 输出: 0
