from typing import Optional


# 链表节点：LeetCode 已经帮你定义好，面试时可能要求自己写
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val    # 这个节点存的值
        self.next = next  # 指向下一个节点；最后一个节点的 next 是 None


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head  # 乌龟：每次走一步
        fast = head  # 兔子：每次走两步
        # fast 要走两步，所以 fast 和 fast.next 都不能是 None
        while fast and fast.next:
            slow = slow.next       # 慢指针走一步
            fast = fast.next.next  # 快指针走两步
            # 先走再比：两人从同一个节点出发，走之前比一定相等
            if slow is fast:  # 是同一个节点（不是值相等）：追上了，有环
                return True
        # 循环结束说明 fast 走到了尽头；有尽头就没有环
        return False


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


# 注意：带环的链表不能转成列表打印，会永远走不完，所以这里只打印结果
if __name__ == "__main__":
    s = Solution()
    print(s.hasCycle(build([3, 2, 0, -4], 1)))  # 输出: True
    print(s.hasCycle(build([1, 2], 0)))         # 输出: True
    print(s.hasCycle(build([1, 2, 3, 4], -1)))  # 输出: False
    print(s.hasCycle(build([1], -1)))           # 输出: False
    print(s.hasCycle(build([], -1)))            # 输出: False
