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
        assert len(out) <= limit, "结果链表比原链表长，可能出现了环"
        head = head.next
    return out


cases = [[], [1], [1, 2], [2, 1], [1, 2, 3], [1, 2, 3, 4, 5], [7, 7, 7],
         [-5000, 0, 5000], [0]]
random.seed(206)
for _ in range(300):
    n = random.randint(0, 40)
    cases.append([random.randint(-5000, 5000) for _ in range(n)])
# 递归写法在 Python 里有递归深度限制（默认约 1000），这里用 500 个节点
cases.append(list(range(500)))

for values in cases:
    got = to_list(s.reverseList(build(values)), len(values))
    assert got == values[::-1], (values, got)

print("OK")
