from collections import deque  # 只有下面测试用的 build 函数用到
from typing import List, Optional


# 二叉树节点：LeetCode 已经帮你定义好，面试时可能要自己写
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val      # 节点里存的数
        self.left = left    # 左孩子（没有就是 None）
        self.right = right  # 右孩子（没有就是 None）


class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        self.dfs(root, res)
        return res

    # dfs(node, res)：把「以 node 为根的这棵树」按中序追加到 res 里
    def dfs(self, node: Optional[TreeNode], res: List[int]) -> None:
        # 结束条件：空树，什么都不用做
        if node is None:
            return
        self.dfs(node.left, res)   # 1) 先把左子树整个遍历完
        res.append(node.val)       # 2) 再访问根（中序：根在中间）
        self.dfs(node.right, res)  # 3) 最后遍历右子树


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
    print(s.inorderTraversal(build([1, None, 2, 3])))  # 输出: [1, 3, 2]
    print(s.inorderTraversal(build([1, 2, 3, 4, 5])))  # 输出: [4, 2, 5, 1, 3]
    print(s.inorderTraversal(build([])))               # 输出: []
    print(s.inorderTraversal(build([1])))              # 输出: [1]
