from typing import Optional


# 链表节点：LeetCode 已经帮你定义好，面试时可能要求自己写
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # 递归出口：空链表或只剩一个节点，反转后还是它自己
        if head is None or head.next is None:
            return head
        # 相信递归：把 head 后面的那一段整个反转，拿到那一段的新头
        new_head = self.reverseList(head.next)
        # head.next 还指着原来的第二个节点，它现在是反转后那一段的尾巴
        head.next.next = head  # 让那个尾巴掉头指回 head
        head.next = None       # head 成为新的尾巴；不断开会和下一个互相指
        return new_head        # 新头一路原样往上返回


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
    head = s.reverseList(build([1, 2]))
    print(to_list(head))  # 输出: [2, 1]
    head = s.reverseList(build([]))
    print(to_list(head))  # 输出: []
