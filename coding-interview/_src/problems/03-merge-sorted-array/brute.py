from typing import List


class Solution:
    def merge(self, nums1: List[int], m: int,
              nums2: List[int], n: int) -> None:
        # 1. 把 nums2 的数抄到 nums1 后面那 n 个空位上
        for j in range(n):
            nums1[m + j] = nums2[j]
        # 2. 整体排个序。list.sort() 是原地排序，直接改 nums1
        nums1.sort()


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    nums1 = [1, 2, 3, 0, 0, 0]
    s.merge(nums1, 3, [2, 5, 6], 3)
    print(nums1)  # 输出: [1, 2, 2, 3, 5, 6]
    nums1 = [0]
    s.merge(nums1, 0, [1], 1)
    print(nums1)  # 输出: [1]
