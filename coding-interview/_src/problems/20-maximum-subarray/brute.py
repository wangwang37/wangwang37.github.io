from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        best = nums[0]  # 至少要选一个数，所以用 nums[0] 当初始值
        # 起点 start
        for start in range(n):
            total = 0  # 从 start 加到 end 的和
            # 终点 end：从 start 开始往后，每次多加一个数
            for end in range(start, n):
                total += nums[end]  # 在上一个和的基础上加一个，不用重算
                if total > best:
                    best = total
        return best


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 输出: 6
    print(s.maxSubArray([1]))                              # 输出: 1
    print(s.maxSubArray([-3, -1, -2]))                     # 输出: -1
