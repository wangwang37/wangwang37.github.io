"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import sys

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()


def valid(nums, target, ans):
    return len(ans) == 2 and ans[0] != ans[1] and nums[ans[0]] + nums[ans[1]] == target


cases = [
    ([2, 7, 11, 15], 9), ([3, 2, 4], 6), ([3, 3], 6),
    ([-1, -2, -3, -4, -5], -8), ([0, 4, 3, 0], 0), ([1, 5], 6),
    ([10**9, -10**9, 7], 0),
]
for nums, t in cases:
    assert valid(nums, t, s.twoSum(list(nums), t)), (nums, t)

random.seed(1)
for _ in range(300):
    n = random.randint(2, 30)
    nums = [random.randint(-50, 50) for _ in range(n)]
    i, j = random.sample(range(n), 2)
    t = nums[i] + nums[j]
    assert valid(nums, t, s.twoSum(list(nums), t)), (nums, t)

print("OK")
