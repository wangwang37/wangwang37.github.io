from collections import deque  # 双端队列：两头进出都是 O(1)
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
        if root is None:  # 空树：直接返回空列表，别把 None 放进队列
            return res
        queue = deque([root])  # 队列：先进先出，一开始只有根（第 1 层）
        while queue:
            # 关键：此刻队列里恰好是「一整层」的节点，先记下有几个
            size = len(queue)
            level = []  # 装这一层的值
            # 只处理 size 个；循环中新加入的孩子属于下一层，这轮不碰
            for _ in range(size):
                node = queue.popleft()  # 从队头取出一个
                level.append(node.val)
                # 把它的孩子排到队尾，下一轮再处理
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            res.append(level)  # 这一层处理完，整层放进答案
        return res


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
