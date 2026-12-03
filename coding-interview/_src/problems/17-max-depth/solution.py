from collections import deque  # 只有下面测试用的 build 函数用到
from typing import Optional


# 二叉树节点：LeetCode 已经帮你定义好，面试时可能要自己写
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val      # 节点里存的数
        self.left = left    # 左孩子（没有就是 None）
        self.right = right  # 右孩子（没有就是 None）


class Solution:
    # 函数的含义：返回「以 root 为根的这棵树」的最大深度
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # 最小的情况：空树一个节点都没有，深度是 0
        if root is None:
            return 0
        # 相信递归：直接拿到左、右子树各自的最大深度
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)
        # 拼出答案：取更深的那一边，再加上根节点自己这 1 层
        return max(left_depth, right_depth) + 1


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
# 只是为了测试，面试不用写：按 LeetCode 的层序数组规则建树，None 表示空
def build(vals):
    if not vals or vals[0] is None:
        return None
    root = TreeNode(vals[0])
    queue = deque([root])  # 排队等着「领孩子」的节点
    i = 1                  # vals 里下一个要用的位置
    while i < len(vals):
        node = queue.popleft()
        if vals[i] is not None:
            node.left = TreeNode(vals[i])
            queue.append(node.left)
        i += 1
        if i < len(vals) and vals[i] is not None:
            node.right = TreeNode(vals[i])
            queue.append(node.right)
        i += 1
    return root


if __name__ == "__main__":
    s = Solution()
    print(s.maxDepth(build([3, 9, 20, None, None, 15, 7])))  # 输出: 3
    print(s.maxDepth(build([1, None, 2])))                   # 输出: 2
    print(s.maxDepth(build([])))                             # 输出: 0
    print(s.maxDepth(build([1])))                            # 输出: 1
