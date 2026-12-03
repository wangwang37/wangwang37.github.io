from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # 从头到尾一个个看，完全没用到「有序」这个条件
        for i in range(len(nums)):
            if nums[i] == target:
                return i
        return -1


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.search([-1, 0, 3, 5, 9, 12], 9))  # 输出: 4
    print(s.search([-1, 0, 3, 5, 9, 12], 2))  # 输出: -1
