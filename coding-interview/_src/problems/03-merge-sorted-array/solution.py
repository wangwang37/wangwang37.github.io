from typing import List


class Solution:
    def merge(self, nums1: List[int], m: int,
              nums2: List[int], n: int) -> None:
        i = m - 1      # 指向 nums1 里「有效部分」的最后一个数
        j = n - 1      # 指向 nums2 的最后一个数
        k = m + n - 1  # 指向 nums1 的最后一个格子：下一个要填的位置
        # 两边都还有数时：比较两个「当前最大」，大的放到 k
        while i >= 0 and j >= 0:
            if nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1  # 填好一个，k 往前挪
        # 走到这里，至少有一边用完了。
        # 如果 nums2 还有剩，它们是最小的几个，依次搬到前面。
        # 如果剩的是 nums1，它们本来就在正确位置，不用管。
        while j >= 0:
            nums1[k] = nums2[j]
            j -= 1
            k -= 1


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    nums1 = [1, 2, 3, 0, 0, 0]
    s.merge(nums1, 3, [2, 5, 6], 3)
    print(nums1)  # 输出: [1, 2, 2, 3, 5, 6]
    nums1 = [4, 5, 6, 0, 0, 0]
    s.merge(nums1, 3, [1, 2, 3], 3)
    print(nums1)  # 输出: [1, 2, 3, 4, 5, 6]
    nums1 = [0]
    s.merge(nums1, 0, [1], 1)
    print(nums1)  # 输出: [1]
