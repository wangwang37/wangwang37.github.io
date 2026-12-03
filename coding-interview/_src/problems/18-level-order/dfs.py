from collections import deque  # 只有下面测试用的 build 函数用到
from typing import List, Optional


# 二叉树节点：LeetCode 已经帮你定义好，面试时可能要自己写
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val      # 节点里存的数
        self.left = left    # 左孩子（没有就是 None）
        self.right = right  # 右孩子（没有就是 None）


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        self.dfs(root, 0, res)  # 根在第 0 层（对应 res[0]）
        return res

    # dfs：把 node 这棵树的每个节点，放进它所在层对应的 res[depth] 里
    def dfs(self, node: Optional[TreeNode], depth: int,
            res: List[List[int]]) -> None:
        if node is None:
            return
        # 第一次来到这一层：res 里还没有这层的列表，先开一个
        if depth == len(res):
            res.append([])
        res[depth].append(node.val)
        # 先左后右：同一层里左边的节点一定先被放进去，顺序就对了
        self.dfs(node.left, depth + 1, res)
        self.dfs(node.right, depth + 1, res)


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
    # 输出: [[3], [9, 20], [15, 7]]
    print(s.levelOrder(build([3, 9, 20, None, None, 15, 7])))
    # 输出: [[1], [2, 3], [4, 5, 6]]
    print(s.levelOrder(build([1, 2, 3, 4, 5, None, 6])))
    print(s.levelOrder(build([1])))  # 输出: [[1]]
    print(s.levelOrder(build([])))   # 输出: []
