import random
from typing import List


class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # 结束条件：0 个或 1 个数，本来就是有序的，原样返回
        if len(nums) <= 1:
            return nums
        # 随便挑一个数当基准（为什么要「随机」挑，后面会讲）
        pivot = random.choice(nums)
        # 准备三个新列表：小于基准 / 等于基准 / 大于基准
        less, equal, greater = [], [], []
        for x in nums:
            if x < pivot:
                less.append(x)
            elif x == pivot:
                equal.append(x)
            else:
                greater.append(x)
        # 「小于」「大于」两堆各自递归排好，再按 小 + 等 + 大 拼起来
        return self.sortArray(less) + equal + self.sortArray(greater)


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.sortArray([5, 2, 3, 1]))           # 输出: [1, 2, 3, 5]
    print(s.sortArray([5, 1, 1, 2, 0, 0]))     # 输出: [0, 0, 1, 1, 2, 5]
    print(s.sortArray([6, 3, 8, 5, 2, 7, 4]))  # 输出: [2, 3, 4, 5, 6, 7, 8]
