from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        # 第一趟：把非零数依次「覆盖」到前面
        slow = 0  # 下一个非零数要写到的位置
        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow] = nums[fast]  # 直接覆盖，不交换
                slow += 1
        # 第二趟：slow 及后面的位置全部改成 0
        for i in range(slow, len(nums)):
            nums[i] = 0


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    nums = [0, 1, 0, 3, 12]
    s.moveZeroes(nums)
    print(nums)  # 输出: [1, 3, 12, 0, 0]
    nums = [1, 2, 3]
    s.moveZeroes(nums)
    print(nums)  # 输出: [1, 2, 3]
