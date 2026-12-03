"""隐藏测试：python3 check.py <解法文件.py>，失败会抛 AssertionError。"""
import importlib.util
import random
import sys
from collections import deque

spec = importlib.util.spec_from_file_location("sol", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
s = mod.Solution()
TreeNode = mod.TreeNode


def build(vals):
    if not vals or vals[0] is None:
        return None
    root = TreeNode(vals[0])
    q = deque([root])
    i = 1
    while i < len(vals):
        node = q.popleft()
        if vals[i] is not None:
            node.left = TreeNode(vals[i])
            q.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            q.append(node.right)
        i += 1
    return root


def rand_tree(n):
    if n == 0:
        return None
    left_size = random.randint(0, n - 1)
    root = TreeNode(random.randint(-100, 100))
    root.left = rand_tree(left_size)
    root.right = rand_tree(n - 1 - left_size)
    return root


def chain(n, go_left):
    root = None
    for v in range(n):
        node = TreeNode(v)
        if go_left:
            node.left = root
        else:
            node.right = root
        root = node
    return root


def ref(root):
    # 参考实现：用 (节点, 层号) 一起入队的普通 BFS
    res = []
    q = deque([(root, 0)]) if root else deque()
    while q:
        node, d = q.popleft()
        if d == len(res):
            res.append([])
        res[d].append(node.val)
        for child in (node.left, node.right):
            if child:
                q.append((child, d + 1))
    return res


fixed = [
    ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
    ([1, 2, 3, 4, 5, None, 6], [[1], [2, 3], [4, 5, 6]]),
    ([1], [[1]]), ([], []), ([1, 2], [[1], [2]]),
    ([1, None, 2, None, 3], [[1], [2], [3]]),
    ([1, 2, 3, 4, None, None, 5], [[1], [2, 3], [4, 5]]),
    ([0, -1, -1, 2, 2, 2, 2], [[0], [-1, -1], [2, 2, 2, 2]]),
]
for vals, want in fixed:
    got = s.levelOrder(build(vals))
    assert got == want, (vals, want, got)

random.seed(18)
for _ in range(500):
    root = rand_tree(random.randint(0, 80))
    assert s.levelOrder(root) == ref(root), "随机树测试失败"
for go_left in (True, False):
    root = chain(400, go_left)
    assert s.levelOrder(root) == ref(root), "链状树测试失败"

print("OK")
