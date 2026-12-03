import random
from typing import List


class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self.quick_sort(nums, 0, len(nums) - 1)
        return nums

    def quick_sort(self, nums: List[int], left: int, right: int) -> None:
        if left >= right:
            return
        # 随机挑一个基准（这里只要它的值，不用先换位置）
        pivot = nums[random.randint(left, right)]
        # 把区间分成四段（「荷兰国旗」分法）：
        #   nums[left..lt-1]   < pivot
        #   nums[lt..i-1]      == pivot
        #   nums[i..gt]        还没看过
        #   nums[gt+1..right]  > pivot
        lt, i, gt = left, left, right
        while i <= gt:
            if nums[i] < pivot:
                # 换到「小于区」末尾；换回来的是看过的数，i 可以前进
                nums[lt], nums[i] = nums[i], nums[lt]
                lt += 1
                i += 1
            elif nums[i] > pivot:
                # 换到「大于区」前面；换回来的数还没看过，所以 i 不动
                nums[i], nums[gt] = nums[gt], nums[i]
                gt -= 1
            else:
                i += 1  # 等于基准：留在中间，直接看下一个
        # 中间 nums[lt..gt] 全等于 pivot，已经归位，只需递归两边
        self.quick_sort(nums, left, lt - 1)
        self.quick_sort(nums, gt + 1, right)


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.sortArray([5, 2, 3, 1]))           # 输出: [1, 2, 3, 5]
    print(s.sortArray([5, 1, 1, 2, 0, 0]))     # 输出: [0, 0, 1, 1, 2, 5]
    print(s.sortArray([2, 2, 1, 2, 3, 2, 2]))  # 输出: [1, 2, 2, 2, 2, 2, 3]
