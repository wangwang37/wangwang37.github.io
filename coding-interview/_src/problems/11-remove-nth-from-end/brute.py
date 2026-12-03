from typing import Optional


# 链表节点：LeetCode 已经帮你定义好，面试时可能要求自己写
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode],
                         n: int) -> Optional[ListNode]:
        # 第一遍：数一数一共有多少个节点
        length = 0
        cur = head
        while cur:
            length += 1
            cur = cur.next
        # 倒数第 n 个 = 正数第 length - n + 1 个（从 1 开始数）
        # 它的前一个是正数第 length - n 个：从 dummy 出发走 length - n 步
        dummy = ListNode(0, head)  # 哑节点：删头节点时它就是「前一个」
        prev = dummy
        # 第二遍：走到要删节点的前一个
        for _ in range(length - n):
            prev = prev.next
        prev.next = prev.next.next  # 跳过要删的节点
        return dummy.next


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
    head = s.removeNthFromEnd(build([1, 2, 3, 4, 5]), 2)
    print(to_list(head))  # 输出: [1, 2, 3, 5]
    head = s.removeNthFromEnd(build([1, 2]), 2)  # 删的是头节点
    print(to_list(head))  # 输出: [2]
