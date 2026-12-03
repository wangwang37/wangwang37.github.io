"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import sys

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()


def reference(prices):
    best = 0
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            best = max(best, prices[j] - prices[i])
    return best


cases = [
    [7, 1, 5, 3, 6, 4], [7, 6, 4, 3, 1], [1], [2, 1], [1, 2], [3, 3, 3],
    [3, 8, 1, 4], [2, 4, 1], [1, 2, 3, 4, 5], [0, 10000], [10000, 0, 10000],
    [2, 1, 2, 1, 0, 1, 2],
]
for prices in cases:
    got = s.maxProfit(list(prices))
    assert got == reference(prices), (prices, got)

random.seed(4)
for _ in range(500):
    n = random.randint(1, 40)
    prices = [random.randint(0, 50) for _ in range(n)]
    got = s.maxProfit(list(prices))
    assert got == reference(prices), (prices, got)

print("OK")
