from typing import Optional


# 链表节点：LeetCode 已经帮你定义好，面试时可能要求自己写
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val    # 这个节点存的值
        self.next = next  # 指向下一个节点；最后一个节点的 next 是 None


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode],
                         n: int) -> Optional[ListNode]:
        # 哑节点接在 head 前面：这样就算要删的是头节点，它也有「前一个」
        dummy = ListNode(0, head)
        slow = dummy
        fast = dummy
        # 第一步：fast 先走 n 步，和 slow 拉开 n 步的距离
        for _ in range(n):
            fast = fast.next
        # 第二步：两个一起走，直到 fast 停在最后一个节点上
        while fast.next:
            slow = slow.next
            fast = fast.next
        # 这时 slow 正好在要删节点的前一个：让它直接跳过要删的节点
        slow.next = slow.next.next
        # 头节点可能已经被删了，所以返回 dummy.next，而不是 head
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
    head = s.removeNthFromEnd(build([1]), 1)
    print(to_list(head))  # 输出: []
    head = s.removeNthFromEnd(build([1, 2]), 1)
    print(to_list(head))  # 输出: [1]
    head = s.removeNthFromEnd(build([1, 2]), 2)  # 删的是头节点
    print(to_list(head))  # 输出: [2]
