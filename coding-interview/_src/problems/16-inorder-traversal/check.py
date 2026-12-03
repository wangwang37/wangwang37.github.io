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


def ref(node, out):
    if node is None:
        return out
    ref(node.left, out)
    out.append(node.val)
    ref(node.right, out)
    return out


fixed = [
    ([1, None, 2, 3], [1, 3, 2]), ([], []), ([1], [1]),
    ([1, 2, 3, 4, 5], [4, 2, 5, 1, 3]),
    ([4, 2, 6, 1, 3, 5, 7], [1, 2, 3, 4, 5, 6, 7]),
    ([1, 2], [2, 1]), ([1, None, 2], [1, 2]),
    ([3, 1, None, None, 2], [1, 2, 3]),
    ([0, 0, 0, None, 0, 0], [0, 0, 0, 0, 0]),
]
for vals, want in fixed:
    got = s.inorderTraversal(build(vals))
    assert got == want, (vals, want, got)

random.seed(16)
for _ in range(400):
    root = rand_tree(random.randint(0, 60))
    got = s.inorderTraversal(root)
    assert got == ref(root, []), "随机树测试失败"
for go_left in (True, False):
    root = chain(400, go_left)
    assert s.inorderTraversal(root) == ref(root, []), "链状树测试失败"

print("OK")
