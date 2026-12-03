"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import sys

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()
ListNode = mod.ListNode


def build(values, pos):
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


def check(values, pos):
    head = build(values, pos)
    expect = pos >= 0 and len(values) > 0
    got = s.hasCycle(head)
    assert got is expect, (values, pos, got)


fixed = [([], -1), ([1], -1), ([1], 0), ([1, 2], -1), ([1, 2], 0), ([1, 2], 1),
         ([3, 2, 0, -4], 1), ([1, 2, 3, 4], -1), ([1, 2, 3], -1),
         # 值全部相同、没有环：如果按「值」判重就会误判
         ([7, 7, 7, 7], -1), ([1, 2, 1], -1), ([5, 5], -1)]
for values, pos in fixed:
    check(values, pos)

random.seed(141)
for _ in range(400):
    n = random.randint(0, 60)
    values = [random.randint(-3, 3) for _ in range(n)]  # 故意让值大量重复
    pos = random.randint(-1, n - 1) if n else -1
    if random.random() < 0.3:
        pos = -1
    check(values, pos)

for n in (10000,):
    check(list(range(n)), -1)
    check(list(range(n)), 0)
    check(list(range(n)), n - 1)
    check(list(range(n)), n // 2)

print("OK")
