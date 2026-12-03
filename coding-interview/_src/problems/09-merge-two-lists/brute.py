from typing import Optional


# 链表节点：LeetCode 已经帮你定义好，面试时可能要求自己写
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode],
                      list2: Optional[ListNode]) -> Optional[ListNode]:
        # 第一步：两条链表各走一遍，把所有值倒进同一个数组
        values = []
        cur = list1
        while cur:
            values.append(cur.val)
            cur = cur.next
        cur = list2
        while cur:
            values.append(cur.val)
            cur = cur.next
        # 第二步：排序
        values.sort()
        # 第三步：按顺序新建节点，一个个接到新链表的尾巴上
        new_head = None  # 新链表的头
        tail = None      # 新链表的最后一个节点
        for v in values:
            node = ListNode(v)
            if new_head is None:  # 第一个节点要单独处理：它就是头
                new_head = node
            else:
                tail.next = node  # 之后的节点：接到尾巴后面
            tail = node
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
    head = s.mergeTwoLists(build([1, 2, 4]), build([1, 3, 4]))
    print(to_list(head))  # 输出: [1, 1, 2, 3, 4, 4]
    head = s.mergeTwoLists(build([]), build([0]))
    print(to_list(head))  # 输出: [0]
