import random
from typing import List


class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # 对整个数组 nums[0..n-1] 做快排；是原地排序，最后返回 nums 本身
        self.quick_sort(nums, 0, len(nums) - 1)
        return nums

    def quick_sort(self, nums: List[int], left: int, right: int) -> None:
        # 结束条件：区间里不到 2 个数（空的或只有 1 个），天然有序
        if left >= right:
            return
        # 分区：基准归位到下标 p，左边都比它小，右边都 >= 它
        p = self.partition(nums, left, right)
        self.quick_sort(nums, left, p - 1)   # 排基准左边那段
        self.quick_sort(nums, p + 1, right)  # 排基准右边那段

    def partition(self, nums: List[int], left: int, right: int) -> int:
        # 1) 随机挑一个位置当基准，先把它换到区间最右边「靠边站」
        r = random.randint(left, right)  # randint 两端都包含
        nums[r], nums[right] = nums[right], nums[r]
        pivot = nums[right]
        # 2) i 是「小于区」的边界：nums[left..i-1] 都 < pivot
        i = left
        for j in range(left, right):  # j 从 left 扫到 right-1
            if nums[j] < pivot:
                # 小的数换到边界处，边界右移一格，「小于区」长大一格
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
        # 3) 扫完了：把基准从最右边换到边界 i，它就归位了
        nums[i], nums[right] = nums[right], nums[i]
        return i


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.sortArray([5, 2, 3, 1]))           # 输出: [1, 2, 3, 5]
    print(s.sortArray([5, 1, 1, 2, 0, 0]))     # 输出: [0, 0, 1, 1, 2, 5]
    print(s.sortArray([6, 3, 8, 5, 2, 7, 4]))  # 输出: [2, 3, 4, 5, 6, 7, 8]
