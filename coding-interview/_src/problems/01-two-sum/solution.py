from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # seen 是一个字典（哈希表）：记录「已经见过的数字 -> 它的下标」
        seen = {}
        # enumerate 每次同时给出：下标 i 和这个位置上的数 x
        for i, x in enumerate(nums):
            need = target - x  # 和 x 配对需要的「另一半」
            # 先查：另一半之前出现过吗？（字典查找平均 O(1)）
            if need in seen:
                # 出现过：另一半的下标在前，当前下标在后
                return [seen[need], i]
            # 再存：没找到，就把自己登记进字典，等后面的数来找
            seen[x] = i
        return []  # 题目保证有解，这行其实走不到


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
if __name__ == "__main__":
    s = Solution()
    print(s.twoSum([2, 7, 11, 15], 9))  # 输出: [0, 1]
    print(s.twoSum([3, 2, 4], 6))       # 输出: [1, 2]
    print(s.twoSum([3, 3], 6))          # 输出: [0, 1]
