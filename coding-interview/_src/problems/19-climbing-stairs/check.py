"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import pathlib
import sys

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

# 参考答案：直接按 f(i) = f(i-1) + f(i-2) 递推
ref = [0, 1, 2]
for i in range(3, 46):
    ref.append(ref[-1] + ref[-2])

# 不带备忘录的直接递归是指数级的，n 大了 Python 要算几十秒，只测到 30
max_n = 30 if pathlib.Path(sys.argv[1]).stem == "recursive" else 45
for n in range(1, max_n + 1):
    got = mod.Solution().climbStairs(n)  # 每次新建对象，避免解法之间互相影响
    assert got == ref[n], (n, got, ref[n])

print("OK")
