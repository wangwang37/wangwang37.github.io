from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # 搜索区间是闭区间 [left, right]，两头的元素都还没排除
        left, right = 0, len(nums) - 1
        # 用 <=：left == right 时区间里还剩 1 个元素，也要检查
        while left <= right:
            # 中间位置；// 是整除，结果向下取整
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                # 中间的数太小，答案只可能在 mid 右边
                # mid 已经检查过了，不用再留在区间里，所以 +1
                left = mid + 1
            else:
                # 中间的数太大，答案只可能在 mid 左边，同理 -1
                right = mid - 1
        # 区间空了（left > right）还没找到，说明不存在
        return -1


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.search([-1, 0, 3, 5, 9, 12], 9))  # 输出: 4
    print(s.search([-1, 0, 3, 5, 9, 12], 2))  # 输出: -1
    print(s.search([-1, 0, 3, 5, 9, 12], 0))  # 输出: 1
    print(s.search([5], 5))                   # 输出: 0
    print(s.search([5], 3))                   # 输出: -1
