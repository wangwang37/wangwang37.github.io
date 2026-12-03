from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        # 第一个数：下标 i
        for i in range(n):
            # 第二个数：只看 i 后面的，避免重复，也避免自己配自己
            for j in range(i + 1, n):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []  # 题目保证有解，这行其实走不到


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.twoSum([2, 7, 11, 15], 9))  # 输出: [0, 1]
    print(s.twoSum([3, 2, 4], 6))       # 输出: [1, 2]
