from typing import List


class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # 对整个数组 nums[0..n-1] 做归并排序，排好后返回 nums 本身
        self.merge_sort(nums, 0, len(nums) - 1)
        return nums

    def merge_sort(self, nums: List[int], left: int, right: int) -> None:
        # 结束条件：区间里不到 2 个数（空的或只有 1 个），天然有序
        if left >= right:
            return
        # 从中间切开；// 是整除（向下取整），保证左半边比整段短
        mid = (left + right) // 2
        self.merge_sort(nums, left, mid)       # 1) 先把左半边排好
        self.merge_sort(nums, mid + 1, right)  # 2) 再把右半边排好
        self.merge(nums, left, mid, right)     # 3) 合并两个有序半边

    def merge(self, nums: List[int], left: int, mid: int, right: int) -> None:
        # 两个有序段：nums[left..mid] 和 nums[mid+1..right]
        tmp = []  # 临时列表，从小到大装合并的结果
        i, j = left, mid + 1  # i 指向左段当前的数，j 指向右段当前的数
        while i <= mid and j <= right:
            # 用 <=：两边相等时先拿左段的，相等元素保持原顺序（稳定）
            if nums[i] <= nums[j]:
                tmp.append(nums[i])
                i += 1
            else:
                tmp.append(nums[j])
                j += 1
        # 有一段先拿完了；另一段剩下的本来就有序，按顺序接到后面
        while i <= mid:
            tmp.append(nums[i])
            i += 1
        while j <= right:
            tmp.append(nums[j])
            j += 1
        # 抄回原数组：tmp[0] 对应 nums[left]，所以下标要加上 left
        for k in range(len(tmp)):
            nums[left + k] = tmp[k]


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.sortArray([5, 2, 3, 1]))        # 输出: [1, 2, 3, 5]
    print(s.sortArray([5, 1, 1, 2, 0, 0]))  # 输出: [0, 0, 1, 1, 2, 5]
    # 输出: [1, 2, 2, 3, 4, 5, 6, 7]
    print(s.sortArray([5, 2, 4, 7, 1, 3, 2, 6]))
