from typing import Optional


# 链表节点：LeetCode 已经帮你定义好，面试时可能要求自己写
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 第一步：从头走到尾，把每个节点的值按顺序存进数组
        values = []
        cur = head
        while cur:
            values.append(cur.val)
            cur = cur.next
        # 第二步：倒着读数组，新建节点，一个一个接到新链表的尾巴上
        new_head = None  # 新链表的头
        tail = None      # 新链表的最后一个节点，新节点要接在它后面
        for v in reversed(values):
            node = ListNode(v)
            if new_head is None:  # 第一个节点没有前一个可接，它就是头
                new_head = node
            else:
                tail.next = node  # 接到尾巴后面
            tail = node           # 新节点成为新的尾巴
        return new_head


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
# build 和 to_list 只是为了测试（列表 <-> 链表互相转换），面试不用写
def build(values):
    head = None
    for v in reversed(values):  # 倒着来，每次把新节点插到最前面
        head = ListNode(v, head)
    return head


def to_list(head):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values


if __name__ == "__main__":
    s = Solution()
    head = s.reverseList(build([1, 2, 3, 4, 5]))
    print(to_list(head))  # 输出: [5, 4, 3, 2, 1]
    head = s.reverseList(build([]))
    print(to_list(head))  # 输出: []
