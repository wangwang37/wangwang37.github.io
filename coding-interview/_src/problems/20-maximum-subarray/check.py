"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import sys

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()


def reference(nums):
    # 枚举所有 [i, j] 区间，直接用 sum 求和
    n = len(nums)
    return max(sum(nums[i:j + 1]) for i in range(n) for j in range(i, n))


cases = [
    [-2, 1, -3, 4, -1, 2, 1, -5, 4], [1], [5, 4, -1, 7, 8], [-3, -1, -2],
    [-1], [0], [-2, -1], [1, -2], [2, -1, 2], [-1, 0, -2], [3, -10, 3],
    [-10**4, -10**4], [10**4] * 5, [1, 2, -100, 3, 4], [-5, 0, -5],
]
for nums in cases:
    got = s.maxSubArray(list(nums))
    assert got == reference(nums), (nums, got)

random.seed(20)
for _ in range(500):
    n = random.randint(1, 30)
    lo = random.choice([-20, -20, -50])
    hi = random.choice([20, 5, -1])  # 有一部分全是负数的数组
    nums = [random.randint(lo, hi) for _ in range(n)]
    got = s.maxSubArray(list(nums))
    assert got == reference(nums), (nums, got)

print("OK")
