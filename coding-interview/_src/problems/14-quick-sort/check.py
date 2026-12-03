"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import pathlib
import random
import sys
import time

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()


def check(nums):
    got = s.sortArray(list(nums))
    assert got == sorted(nums), (nums[:30], got[:30] if got else got)


fixed = [
    [], [1], [0], [-7], [2, 1], [1, 2], [3, 3], [5, 2, 3, 1],
    [5, 1, 1, 2, 0, 0], [6, 3, 8, 5, 2, 7, 4], [-1, -5, 0, 5, 3],
    [50000, -50000, 0, 50000, -50000], [7] * 300, list(range(300)),
    list(range(300, 0, -1)), [2, 1] * 100, [1, 2, 3, 2, 1] * 40,
    [0] * 150 + [1] * 150,
]
for nums in fixed:
    check(nums)

random.seed(14)
for _ in range(600):
    n = random.randint(0, 60)
    hi = random.choice([0, 1, 3, 10, 100, 50000])
    check([random.randint(-hi, hi) for _ in range(n)])
for _ in range(20):
    check([random.randint(-50000, 50000) for _ in range(2000)])
# 已有序 / 逆序的较长数组：随机基准不会退化
check(list(range(-2000, 2000)))
check(list(range(2000, -2000, -1)))

# 三路快排专门处理大量重复元素：5 万个相同的数也要很快排完
if pathlib.Path(sys.argv[1]).stem == "three_way":
    start = time.time()
    check([7] * 50000)
    check([random.randint(0, 2) for _ in range(50000)])
    assert time.time() - start < 5, "三路快排处理大量重复元素太慢"

print("OK")
