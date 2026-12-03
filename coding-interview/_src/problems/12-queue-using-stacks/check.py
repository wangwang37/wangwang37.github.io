"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import sys
from collections import deque

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
MyQueue = mod.MyQueue


def run_ops(ops):
    """按顺序执行操作，每一步都和参考实现 deque 对比。"""
    q, ref = MyQueue(), deque()
    for step, (op, arg) in enumerate(ops):
        if op == "push":
            q.push(arg)
            ref.append(arg)
        elif op == "pop":
            got, want = q.pop(), ref.popleft()
            assert got == want, (step, ops, got, want)
        elif op == "peek":
            got, want = q.peek(), ref[0]
            assert got == want, (step, ops, got, want)
        else:
            got, want = q.empty(), len(ref) == 0
            assert got is want, (step, ops, got, want)


# LeetCode 示例
run_ops([("push", 1), ("push", 2), ("peek", None), ("pop", None), ("empty", None)])
# 新建的队列是空的
run_ops([("empty", None)])
# 「输出栈不空时不能倒」的关键场景：pop 一次后再 push，再连续 pop
run_ops([("push", 1), ("push", 2), ("pop", None), ("push", 3), ("peek", None),
         ("pop", None), ("pop", None), ("empty", None)])
# 交替进出
run_ops([("push", i) if k % 2 == 0 else ("pop", None)
         for k, i in enumerate(range(40))] + [("empty", None)])

rnd = random.Random(12)
for _ in range(400):
    ops, size = [], 0
    for _ in range(rnd.randint(1, 60)):
        r = rnd.random()
        if size == 0 or r < 0.45:
            ops.append(("push", rnd.randint(-100, 100)))
            size += 1
        elif r < 0.7:
            ops.append(("pop", None))
            size -= 1
        elif r < 0.9:
            ops.append(("peek", None))
        else:
            ops.append(("empty", None))
    ops.append(("empty", None))
    run_ops(ops)

# 较长的序列：先大量进，再进出交错，最后全部出
ops = [("push", i) for i in range(1500)]
for i in range(1500):
    ops += [("pop", None), ("push", 10000 + i), ("peek", None)]
ops += [("pop", None)] * 1500 + [("empty", None)]
run_ops(ops)

print("OK")
