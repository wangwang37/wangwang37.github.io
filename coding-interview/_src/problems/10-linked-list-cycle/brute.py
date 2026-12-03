from typing import Optional


# 链表节点：LeetCode 已经帮你定义好，面试时可能要求自己写
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # 记录走过的「节点」——存的是节点对象本身，不是节点的值
        seen = set()
        cur = head
        while cur:
            if cur in seen:  # 这个节点以前来过：绕回来了，有环
                return True
            seen.add(cur)    # 第一次来，记下来
            cur = cur.next
        return False  # 走到了 None，链表有尽头，没有环


# ===== 以下是本地测试代码，面试时只需写上面的 Solution =====
# build 只是为了测试，面试不用写：按 values 建链表，
# pos >= 0 时把尾节点的 next 连回第 pos 个节点（从 0 数），形成环
def build(values, pos):
    nodes = [ListNode(v) for v in values]  # 先把节点都建出来
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]       # 依次连起来
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]        # 尾巴连回第 pos 个节点
    return nodes[0] if nodes else None


if __name__ == "__main__":
    s = Solution()
    print(s.hasCycle(build([3, 2, 0, -4], 1)))  # 输出: True
    # 值有重复但没有环：存节点不会误判，存值就会误判
    print(s.hasCycle(build([1, 2, 1], -1)))     # 输出: False
