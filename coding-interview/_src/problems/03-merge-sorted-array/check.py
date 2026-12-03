"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import sys

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()


def check(a, b):
    a, b = sorted(a), sorted(b)
    m, n = len(a), len(b)
    nums1 = a + [0] * n
    s.merge(nums1, m, list(b), n)  # 必须原地修改 nums1
    assert nums1 == sorted(a + b), (a, b, nums1)


cases = [
    ([1, 2, 3], [2, 5, 6]), ([1], []), ([], [1]), ([4, 5, 6], [1, 2, 3]),
    ([1, 2, 3], [4, 5, 6]), ([2, 2], [2, 2]), ([0], [0]), ([-1, 0], [-3]),
    ([1, 5, 9], [2]), ([7], [1, 2, 3, 8]), ([-10**9], [10**9]), ([], []),
]
for a, b in cases:
    check(a, b)

random.seed(3)
for _ in range(500):
    a = [random.randint(-20, 20) for _ in range(random.randint(0, 15))]
    b = [random.randint(-20, 20) for _ in range(random.randint(0, 15))]
    check(a, b)

print("OK")
