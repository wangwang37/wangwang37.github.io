class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n  # 1 阶 1 种，2 阶 2 种
        # dp[i] 只依赖前两个数，所以不用整张表，只记两个变量：
        prev_prev = 1  # 相当于 dp[i-2]，一开始是 dp[1]
        prev = 2       # 相当于 dp[i-1]，一开始是 dp[2]
        for i in range(3, n + 1):
            cur = prev + prev_prev  # dp[i] = dp[i-1] + dp[i-2]
            # 两个变量整体往前挪一格，为算 dp[i+1] 做准备
            # 顺序不能反：先把旧的 prev 交给 prev_prev，再更新 prev
            prev_prev = prev
            prev = cur
        return prev  # 循环结束时，prev 就是 dp[n]


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.climbStairs(1))   # 输出: 1
    print(s.climbStairs(2))   # 输出: 2
    print(s.climbStairs(3))   # 输出: 3
    print(s.climbStairs(5))   # 输出: 8
    print(s.climbStairs(45))  # 输出: 1836311903
