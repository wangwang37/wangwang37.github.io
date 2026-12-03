"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import sys

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()
ListNode = mod.ListNode


def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head, limit):
    """转成列表；节点数超过 limit 说明结果里出现了环或多余节点"""
    out = []
    while head is not None:
        out.append(head.val)
        assert len(out) <= limit, "结果链表太长，可能出现了环"
        head = head.next
    return out


def check(values, n):
    got = to_list(s.removeNthFromEnd(build(values), n), len(values))
    expect = values[:len(values) - n] + values[len(values) - n + 1:]
    assert got == expect, (values, n, got)


fixed = [([1, 2, 3, 4, 5], 2), ([1], 1), ([1, 2], 1), ([1, 2], 2),
         ([1, 2, 3], 3), ([1, 2, 3], 1), ([5, 5, 5], 2), ([0, 0], 2)]
for values, n in fixed:
    check(values, n)

random.seed(19)
for _ in range(400):
    size = random.randint(1, 30)  # 题目保证至少 1 个节点
    values = [random.randint(0, 100) for _ in range(size)]
    check(values, random.randint(1, size))

# 长度 30 的链表，n 取遍 1..30
values = list(range(30))
for n in range(1, 31):
    check(values, n)

print("OK")
