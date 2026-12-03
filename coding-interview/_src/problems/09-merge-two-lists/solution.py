from typing import Optional


# 链表节点：LeetCode 已经帮你定义好，面试时可能要求自己写
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val    # 这个节点存的值
        self.next = next  # 指向下一个节点；最后一个节点的 next 是 None


class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode],
                      list2: Optional[ListNode]) -> Optional[ListNode]:
        # 哑节点：一个假的头，值随便，只为了让 tail 一开始就有地方可接
        dummy = ListNode()
        tail = dummy  # tail 永远指向新链表的最后一个节点
        # 两条都还有节点时，才需要比较谁小
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1   # 把 list1 的当前节点接到尾巴后面
                list1 = list1.next  # list1 往后走一格
            else:
                tail.next = list2   # 把 list2 的当前节点接到尾巴后面
                list2 = list2.next  # list2 往后走一格
            tail = tail.next  # 尾巴挪到刚接上的那个节点
        # 走到这里，至少有一条已经空了；另一条剩下的本来就有序，整段接上
        tail.next = list1 if list1 else list2
        return dummy.next  # 哑节点后面的那个，才是真正的头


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
