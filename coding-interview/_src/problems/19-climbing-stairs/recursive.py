class Solution:
    def climbStairs(self, n: int) -> int:
        # 最简单的两种情况，直接知道答案（递归的「出口」）
        if n == 1:
            return 1  # 1 阶：只有「迈 1 阶」这一种
        if n == 2:
            return 2  # 2 阶：「1 + 1」或者「直接迈 2 阶」
        # 最后一步要么迈 1 阶（从第 n-1 阶上来），
        # 要么迈 2 阶（从第 n-2 阶上来），两类走法加起来
        return self.climbStairs(n - 1) + self.climbStairs(n - 2)


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.climbStairs(2))   # 输出: 2
    print(s.climbStairs(3))   # 输出: 3
    print(s.climbStairs(5))   # 输出: 8
    print(s.climbStairs(10))  # 输出: 89
    # 别在这里试 n = 45：要递归二十多亿次，Python 会算很久
