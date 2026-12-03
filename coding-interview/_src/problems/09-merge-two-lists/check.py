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


cases = [([], []), ([], [0]), ([0], []), ([1, 2, 4], [1, 3, 4]),
         ([1], [2]), ([2], [1]), ([5, 5], [5, 5]), ([1, 2, 3], [4, 5, 6]),
         ([4, 5, 6], [1, 2, 3]), ([-100, 0, 100], [-50, 50])]
random.seed(21)
for _ in range(400):
    a = sorted(random.randint(-100, 100) for _ in range(random.randint(0, 50)))
    b = sorted(random.randint(-100, 100) for _ in range(random.randint(0, 50)))
    cases.append((a, b))

for a, b in cases:
    got = to_list(s.mergeTwoLists(build(a), build(b)), len(a) + len(b))
    assert got == sorted(a + b), (a, b, got)

print("OK")
