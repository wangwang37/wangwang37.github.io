from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        # 1. 新建一个列表，按原顺序装进所有非零数
        result = []
        for x in nums:
            if x != 0:
                result.append(x)
        # 2. 少了几个数，就在后面补几个 0
        while len(result) < len(nums):
            result.append(0)
        # 3. 一个个抄回 nums。注意不能写 nums = result（见下方讲解）
        for i in range(len(nums)):
            nums[i] = result[i]


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    nums = [0, 1, 0, 3, 12]
    s.moveZeroes(nums)
    print(nums)  # 输出: [1, 3, 12, 0, 0]
    nums = [0]
    s.moveZeroes(nums)
    print(nums)  # 输出: [0]
