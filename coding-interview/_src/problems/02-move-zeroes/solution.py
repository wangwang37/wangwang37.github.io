from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        # slow：下一个非零数应该放到的位置
        # （slow 左边的格子已经全是非零数，而且保持了原来的先后顺序）
        slow = 0
        # fast：从头到尾扫描每一个数
        for fast in range(len(nums)):
            if nums[fast] != 0:
                # 遇到非零数：和 slow 位置的数交换，把它「请」到前面去
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow += 1  # slow 这个位置放好了，往后挪一格
            # 遇到 0：什么都不做，fast 继续往后走，0 被留在后面
        # 不需要 return：题目要求直接修改传进来的 nums


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    nums = [0, 1, 0, 3, 12]
    s.moveZeroes(nums)  # 没有返回值，直接改的是 nums 本身
    print(nums)  # 输出: [1, 3, 12, 0, 0]
    nums = [0]
    s.moveZeroes(nums)
    print(nums)  # 输出: [0]
    nums = [4, 2, 0, 0, 5]
    s.moveZeroes(nums)
    print(nums)  # 输出: [4, 2, 5, 0, 0]
