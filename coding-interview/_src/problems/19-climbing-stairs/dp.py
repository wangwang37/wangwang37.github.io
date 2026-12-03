class Solution:
    def climbStairs(self, n: int) -> int:
        # n 是 1 或 2 时直接返回答案（1 种、2 种）
        # 同时避免下面 dp[2] 越界：n = 1 时数组只有 2 格
        if n <= 2:
            return n
        # dp[i]：爬到第 i 阶的走法数。开 n+1 格，下标 0 不用
        dp = [0] * (n + 1)
        dp[1] = 1  # 初始值
        dp[2] = 2  # 初始值
        # 从小到大填表：算 dp[i] 时，dp[i-1] 和 dp[i-2] 都已经填好了
        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]  # 状态转移
        return dp[n]


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.climbStairs(1))   # 输出: 1
    print(s.climbStairs(3))   # 输出: 3
    print(s.climbStairs(5))   # 输出: 8
    print(s.climbStairs(45))  # 输出: 1836311903
