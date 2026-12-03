from collections import deque  # 双端队列：两头进出都是 O(1)
from typing import Optional


# 二叉树节点：LeetCode 已经帮你定义好，面试时可能要自己写
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val      # 节点里存的数
        self.left = left    # 左孩子（没有就是 None）
        self.right = right  # 右孩子（没有就是 None）


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        queue = deque([root])  # 队列：先进先出，一开始只有根（第 1 层）
        depth = 0
        while queue:
            # 进入循环时，队列里恰好是「一整层」的节点
            depth += 1         # 每处理完一层，层数 +1
            size = len(queue)  # 这一层有几个节点，先记下来
            for _ in range(size):
                node = queue.popleft()  # 从队头取出一个
                # 把它的孩子排到队尾（它们属于下一层）
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return depth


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
