"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import sys

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()


def ref(nums, target):
    return nums.index(target) if target in nums else -1


cases = [
    ([-1, 0, 3, 5, 9, 12], 9), ([-1, 0, 3, 5, 9, 12], 2), ([-1, 0, 3, 5, 9, 12], 0),
    ([-1, 0, 3, 5, 9, 12], -1), ([-1, 0, 3, 5, 9, 12], 12), ([-1, 0, 3, 5, 9, 12], 13),
    ([-1, 0, 3, 5, 9, 12], -5), ([5], 5), ([5], 3), ([5], 7), ([1, 3], 1), ([1, 3], 3),
    ([1, 3], 2), ([1, 3], 0), ([1, 3], 4), ([2, 5, 8], 5),
    ([-2**31, 0, 2**31 - 1], 2**31 - 1), ([-2**31, 0, 2**31 - 1], -2**31),
]
for nums, t in cases:
    got = s.search(list(nums), t)
    assert got == ref(nums, t), (nums, t, got)

rnd = random.Random(13)
for _ in range(1500):
    n = rnd.randint(1, 40)
    nums = sorted(rnd.sample(range(-200, 200), n))
    if rnd.random() < 0.6:
        t = rnd.choice(nums)
    else:
        t = rnd.randint(-210, 210)
    got = s.search(list(nums), t)
    assert got == ref(nums, t), (nums, t, got)

# 每个位置都查一遍，再查每个「缝隙」
nums = list(range(0, 2000, 2))
for i, v in enumerate(nums):
    assert s.search(nums, v) == i, v
    assert s.search(nums, v + 1) == -1, v + 1
assert s.search(nums, -1) == -1

print("OK")
