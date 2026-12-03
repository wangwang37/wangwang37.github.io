from typing import Optional


# 链表节点：LeetCode 已经帮你定义好，面试时可能要求自己写
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode],
                      list2: Optional[ListNode]) -> Optional[ListNode]:
        # 递归出口：有一条是空的，合并结果就是另一条
        if list1 is None:
            return list2
        if list2 is None:
            return list1
        # 两个头里小的那个，就是合并后的头；
        # 它后面接上「剩下的部分合并后的结果」（交给递归去做）
        if list1.val <= list2.val:
            list1.next = self.mergeTwoLists(list1.next, list2)
            return list1
        else:
            list2.next = self.mergeTwoLists(list1, list2.next)
            return list2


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
    head = s.mergeTwoLists(build([1, 2, 4]), build([1, 3, 4]))
    print(to_list(head))  # 输出: [1, 1, 2, 3, 4, 4]
    head = s.mergeTwoLists(build([]), build([]))
    print(to_list(head))  # 输出: []
    head = s.mergeTwoLists(build([]), build([0]))
    print(to_list(head))  # 输出: [0]
