from typing import List


class Solution:
    def climbStairs(self, n: int) -> int:
        # 备忘录：memo[i] 记录「爬到第 i 阶有几种走法」
        # 走法数至少是 1，所以可以用 0 表示「还没算过」
        memo = [0] * (n + 1)
        return self.ways(n, memo)

    def ways(self, i: int, memo: List[int]) -> int:
        if i == 1:
            return 1
        if i == 2:
            return 2
        # 算过了：直接查备忘录，不再往下递归
        if memo[i] != 0:
            return memo[i]
        # 没算过：照常递归，算完先记进备忘录，再返回
        memo[i] = self.ways(i - 1, memo) + self.ways(i - 2, memo)
        return memo[i]


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.climbStairs(2))   # 输出: 2
    print(s.climbStairs(3))   # 输出: 3
    print(s.climbStairs(5))   # 输出: 8
    print(s.climbStairs(10))  # 输出: 89
    print(s.climbStairs(45))  # 输出: 1836311903
