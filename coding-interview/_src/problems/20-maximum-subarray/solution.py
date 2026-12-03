from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # cur：以当前这个数结尾的子数组，最大的和（就是 dp[i]）
        # best：到目前为止见过的最大子数组和
        # 都用 nums[0] 开头：不能用 0，否则全是负数时会算错
        cur = nums[0]
        best = nums[0]
        for i in range(1, len(nums)):
            # 前面攒下的 cur 如果是负数，接上它只会拖后腿，
            # 不如扔掉，从 nums[i] 重新开始
            cur = max(cur + nums[i], nums[i])
            best = max(best, cur)  # 随时记下最好成绩
        return best


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 输出: 6
    print(s.maxSubArray([1]))                              # 输出: 1
    print(s.maxSubArray([5, 4, -1, 7, 8]))                 # 输出: 23
    print(s.maxSubArray([-3, -1, -2]))                     # 输出: -1
