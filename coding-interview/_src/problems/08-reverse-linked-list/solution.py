from typing import Optional


# 链表节点：LeetCode 已经帮你定义好，面试时可能要求自己写
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val    # 这个节点存的值
        self.next = next  # 指向下一个节点；最后一个节点的 next 是 None


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None  # 已经反转好的那一段的头；一开始还没反转任何节点
        cur = head   # 当前要「掉头」的节点
        while cur:   # cur 不是 None，说明还有节点没处理
            nxt = cur.next   # ① 先记住后面的路，不然掉头后就找不到了
            cur.next = prev  # ② 掉头：让当前节点指向前一个节点
            prev = cur       # ③ prev 往前挪一格
            cur = nxt        # ④ cur 往前挪一格（走刚才记住的路）
        # 循环结束时 cur 是 None，prev 停在原来的最后一个节点，它就是新的头
        return prev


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
    head = s.reverseList(build([]))  # 空链表
    print(to_list(head))  # 输出: []
