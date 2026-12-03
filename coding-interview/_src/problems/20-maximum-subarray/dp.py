from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        # dp[i]：「必须以 nums[i] 结尾」的子数组里，最大的和
        dp = [0] * n
        dp[0] = nums[0]  # 以 nums[0] 结尾的子数组只有它自己
        for i in range(1, n):
            # 二选一：接在「以 i-1 结尾的最好子数组」后面，
            # 或者不要前面的，从 nums[i] 自己重新开始
            dp[i] = max(dp[i - 1] + nums[i], nums[i])
        # 最好的子数组可能在任何位置结尾，所以取整张表的最大值
        return max(dp)


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 输出: 6
    print(s.maxSubArray([5, 4, -1, 7, 8]))                 # 输出: 23
    print(s.maxSubArray([-3, -1, -2]))                     # 输出: -1
