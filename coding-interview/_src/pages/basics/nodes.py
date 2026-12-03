# 链表节点：一个值 + 一个指向下一个节点的「箭头」
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# 二叉树节点：一个值 + 左孩子 + 右孩子
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# 手动搭一个链表 1 -> 2 -> 3
head = ListNode(1, ListNode(2, ListNode(3)))
cur = head
while cur:                  # cur 不是 None 就继续
    print(cur.val, end=" ")
    cur = cur.next          # 顺着箭头走到下一个节点
print()                     # 输出: 1 2 3

# 手动搭一棵树：根是 1，左孩子 2，右孩子 3
root = TreeNode(1, TreeNode(2), TreeNode(3))
print(root.left.val, root.right.val)  # 输出: 2 3
print(root.left.left is None)         # 输出: True
