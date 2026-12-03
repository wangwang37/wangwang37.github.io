"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import sys

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()


def expected(nums):
    nonzero = [x for x in nums if x != 0]
    return nonzero + [0] * (len(nums) - len(nonzero))


def check(nums):
    arr = list(nums)
    s.moveZeroes(arr)  # 必须原地修改 arr 本身
    assert arr == expected(nums), (nums, arr)


cases = [
    [0, 1, 0, 3, 12], [0], [1], [0, 0, 0], [1, 2, 3], [0, 0, 1], [1, 0, 0],
    [4, 2, 0, 0, 5], [-1, 0, -2, 0, 0, 3], [0, -5], [2, 1], [0, 0, 0, 7],
    [2**31 - 1, 0, -2**31],
]
for nums in cases:
    check(nums)

random.seed(2)
for _ in range(500):
    n = random.randint(1, 30)
    nums = [random.choice([0, 0, random.randint(-9, 9)]) for _ in range(n)]
    check(nums)

print("OK")
